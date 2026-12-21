"""Build the NOLEUNJA LAB blog using only the Python standard library."""

import argparse
import html
import json
import re
import shutil
import tempfile
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from email.utils import format_datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGE_SIZE = 12
ARTICLE_TYPES = {'concept', 'practice', 'performance', 'quality-check', 'ai-application', 'decision-log'}
PLATFORMS = {'웹', '모바일 웹', 'Android 앱', 'iOS 앱', '데스크톱 앱', '플랫폼 공통'}
ID = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
RESERVED_IDS = {'main', 'article-title', 'answer-title', 'article-toc', 'references', 'ai-note', 'author-note', 'related'}
BODY_TAGS = set('section div p h2 h3 a strong em ul ol li table caption thead tbody tr th td figure figcaption img pre code blockquote span dl dt dd br hr details summary time'.split())
BODY_ATTRS = set('id class href src alt width height scope colspan rowspan loading decoding datetime aria-label role tabindex start'.split())
VOID_TAGS = {'img', 'br', 'hr', 'meta', 'link', 'input', 'source', 'wbr'}
TOPIC_IDS = {'quality-strategy', 'test-methods', 'automation-api', 'ai-quality', 'non-functional-quality', 'qrel'}
SHARED_ASSETS = {'css/site.css', 'js/site.js', 'brand/favicon.svg'}


class BuildError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise BuildError(message)


def esc(value):
    return html.escape(str(value), quote=True)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def timestamp(value):
    try:
        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
        require(parsed.tzinfo is not None, '날짜에는 시각과 시간대가 필요합니다.')
        return parsed
    except (AttributeError, TypeError, ValueError) as error:
        raise BuildError('잘못된 날짜·시각: %r' % value) from error


def safe_url(value, external=False):
    require(text(value), 'URL이 비어 있습니다.')
    require(not any(ord(c) <= 32 for c in value) and '\\' not in value, 'URL에 공백·제어 문자가 있습니다.')
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc:
        require(parsed.scheme in {'https', 'http'} and parsed.hostname and not parsed.username and not parsed.password,
                'HTTP(S) 절대 URL만 허용합니다: %s' % value)
    else:
        require(not external and value.startswith(('/', '#')) and not value.startswith('//'), '루트 상대 경로·앵커만 허용합니다.')
    require('..' not in unquote(parsed.path).split('/'), '상위 경로를 가리키는 URL은 허용하지 않습니다.')
    return value


def json_script(data):
    return json.dumps(data, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')


class BodyCheck(HTMLParser):
    """Reject executable markup; collect real headings for the static TOC."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set(RESERVED_IDS)
        self.stack = []
        self.headings = []
        self.heading = None
        self.urls = []

    def handle_starttag(self, tag, attrs):
        require(tag in BODY_TAGS, '본문에 허용되지 않은 태그: ' + tag)
        values = dict(attrs)
        require(len(values) == len(attrs), '중복 HTML 속성이 있습니다.')
        for key, value in attrs:
            require(key in BODY_ATTRS and value is not None, '본문에 허용되지 않은 속성: ' + key)
            if key in {'href', 'src'}:
                safe_url(value)
                self.urls.append(value)
            if key == 'id':
                require(ID.fullmatch(value) and value not in self.ids, '잘못되거나 중복된 본문 ID: ' + value)
                self.ids.add(value)
        if tag == 'img':
            require(all(k in values for k in ('src', 'alt', 'width', 'height')), '이미지에 src·alt·width·height가 필요합니다.')
            require(all(values[k].isdigit() and int(values[k]) > 0 for k in ('width', 'height')), '이미지 크기가 잘못되었습니다.')
        if tag in {'h2', 'h3'}:
            require(self.heading is None and 'id' in values, '각 제목에 고유 ID가 필요합니다.')
            require(tag != 'h3' or bool(self.headings), 'H2 없이 H3으로 시작할 수 없습니다.')
            self.heading = [tag, values['id'], '']
        if tag not in VOID_TAGS:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        require(bool(self.stack) and self.stack[-1] == tag, 'HTML 닫는 태그가 맞지 않습니다: ' + tag)
        self.stack.pop()
        if self.heading and tag == self.heading[0]:
            require(text(self.heading[2]), '본문 제목이 비어 있습니다.')
            self.headings.append(tuple(self.heading))
            self.heading = None

    def handle_data(self, data):
        if self.heading:
            self.heading[2] += data

    def handle_decl(self, decl):
        raise BuildError('본문에 문서 선언을 넣을 수 없습니다.')

    def unknown_decl(self, decl):
        raise BuildError('본문에 특수 HTML 선언을 넣을 수 없습니다.')

    def handle_pi(self, data):
        raise BuildError('본문에 처리 명령을 넣을 수 없습니다.')

    def handle_comment(self, data):
        raise BuildError('본문 HTML 주석은 제거하고 작성 기록에 남겨주세요.')

    def finish(self):
        require(not self.stack, '닫히지 않은 본문 태그가 있습니다.')
        require(self.headings, '본문에 H2 제목이 필요합니다.')


def read_json(path):
    require(not path.is_symlink(), '원본 파일에 심볼릭 링크를 사용할 수 없습니다.')
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise BuildError('JSON 읽기 실패: %s — %s' % (path, error)) from error


def load_articles(source, settings, preview):
    now = datetime.now(timezone.utc)
    articles = []
    require(not (source / 'articles').is_symlink(), '글 원본 디렉터리에 심볼릭 링크를 사용할 수 없습니다.')
    for directory in sorted((source / 'articles').glob('*')):
        require(directory.is_dir() and not directory.is_symlink(), '글 원본은 일반 디렉터리여야 합니다.')
        meta = read_json(directory / 'meta.json')
        slug = meta.get('slug', '')
        require(isinstance(slug, str) and ID.fullmatch(slug) and slug == directory.name, 'slug와 글 디렉터리가 일치해야 합니다.')
        require(meta.get('status') in {'draft', 'reviewed', 'published'}, '알 수 없는 글 상태: ' + slug)
        published = timestamp(meta['publishedAt']) if meta.get('publishedAt') else None
        if not preview and (meta['status'] != 'published' or (published and published > now)):
            continue
        for field in ('title', 'description', 'audience', 'question', 'summary', 'scope'):
            require(text(meta.get(field)), '%s: %s가 필요합니다.' % (slug, field))
        require(meta.get('category') in settings['topics'], '알 수 없는 카테고리: ' + slug)
        require(meta.get('articleType') in ARTICLE_TYPES, '알 수 없는 글 유형: ' + slug)
        require(isinstance(meta.get('topics'), list) and meta['topics'] and all(text(t) for t in meta['topics']), '세부 주제가 필요합니다.')
        require(isinstance(meta.get('platforms'), list) and meta['platforms'] and set(meta['platforms']) <= PLATFORMS, '플랫폼 범위를 확인하세요.')
        author = meta.get('author')
        require(author is None or author in settings['authors'], '알 수 없는 작성자: ' + slug)
        require(isinstance(meta.get('sources'), list) and meta['sources'], '근거 자료가 필요합니다: ' + slug)
        for item in meta['sources']:
            require(all(text(item.get(k)) for k in ('title', 'url', 'accessedAt', 'supports')), '출처 정보가 부족합니다.')
            safe_url(item['url'], external=True)
            try:
                require(date.fromisoformat(item['accessedAt']) <= now.date(), '미래의 출처 확인일입니다.')
            except ValueError as error:
                raise BuildError('출처 확인일은 YYYY-MM-DD로 작성합니다.') from error
        ai = meta.get('aiAssistance')
        require(isinstance(ai, dict) and isinstance(ai.get('used'), bool) and text(ai.get('tasks')), 'AI 활용 범위를 명시하세요.')
        if not preview:
            require(author and published, '발행 글에 실제 작성자와 발행 시각이 필요합니다.')
            reviewer = meta.get('reviewer')
            require(isinstance(reviewer, dict) and all(text(reviewer.get(k)) for k in ('name', 'mode', 'scope')), '발행 글에 실제 검토 정보가 필요합니다.')
            require(reviewer['mode'] in {'self', 'peer', 'ai'}, '검토 방식은 self, peer 또는 ai입니다.')
            require(timestamp(meta.get('reviewedAt')) <= now, '검토 시각은 미래일 수 없습니다.')
            if reviewer['mode'] == 'ai':
                require(ai['used'] and ai.get('humanReview') in (None, ''), 'AI 단독 검토를 사람 검토로 표시할 수 없습니다.')
            else:
                require(text(ai.get('humanReview')), '실제로 수행한 사람 검토 범위가 필요합니다.')
            require(not re.search(r'\{\{|\}\}', json.dumps(meta)), '발행 메타데이터에 자리표시자가 있습니다.')
        if meta.get('modifiedAt'):
            modified = timestamp(meta['modifiedAt'])
            require(published and published <= modified <= now, '수정 시각은 발행 이후 실제 과거 시각이어야 합니다.')
            require(isinstance(meta.get('changeLog'), list) and meta['changeLog'], '내용 수정에는 수정 이력이 필요합니다.')
            for entry in meta['changeLog']:
                require(text(entry.get('date')) and text(entry.get('summary')), '수정 이력에 날짜와 내용을 적어주세요.')
                try:
                    require(published.date() <= date.fromisoformat(entry['date']) <= modified.date(), '수정 이력 날짜를 확인하세요.')
                except ValueError as error:
                    raise BuildError('수정 이력 날짜가 잘못되었습니다.') from error
        body_path = directory / 'body.html'
        require(body_path.is_file() and not body_path.is_symlink(), '일반 body.html 파일이 필요합니다.')
        body = body_path.read_text(encoding='utf-8')
        if not preview:
            require(not re.search(r'\{\{|\}\}', body), '발행 본문에 자리표시자가 있습니다.')
        parser = BodyCheck()
        parser.feed(body)
        parser.close()
        parser.finish()
        assets = meta.get('assets', [])
        require(isinstance(assets, list), 'assets는 파일명 목록입니다.')
        for name in assets:
            require(isinstance(name, str) and re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]*', name), '잘못된 자산 파일명입니다.')
            require(Path(name).suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp', '.avif', '.gif', '.pdf', '.txt', '.csv'}, '허용되지 않은 자산 형식입니다.')
            asset = directory / 'assets' / name
            require(not (directory / 'assets').is_symlink() and asset.is_file() and not asset.is_symlink(), '자산에 외부 파일·심볼릭 링크를 사용할 수 없습니다.')
        for url in parser.urls:
            if url.startswith('/assets/'):
                require(url in ['/assets/articles/%s/%s' % (slug, name) for name in assets], '본문 자산을 assets 목록에 명시하세요: ' + url)
        related = meta.get('relatedArticles', [])
        require(isinstance(related, list) and len(related) <= 3 and len(set(related)) == len(related), '관련 글은 중복 없는 최대 3개입니다.')
        require(all(isinstance(s, str) and ID.fullmatch(s) and s != slug for s in related), '잘못된 관련 글 식별자입니다.')
        meta.update(_body=body, _headings=parser.headings, _source=directory, _published=published)
        articles.append(meta)
    articles.sort(key=lambda a: (-(a['_published'].timestamp() if a['_published'] else 0), a['slug']))
    return articles


def brand():
    return '<a class="brand" href="/" aria-label="노른자랩 홈"><span class="brand-mark" aria-hidden="true"></span><span>노른자랩<small>NOLEUNJA LAB</small></span></a>'


class Site:
    def __init__(self, output, settings, articles, preview):
        self.output, self.settings, self.articles, self.preview = output, settings, articles, preview
        self.base = settings['url']
        self.pages = []

    def canonical(self, path):
        return self.base + path

    def link(self, path, label, active=False, css=''):
        current = ' aria-current="page"' if active else ''
        return '<a href="%s"%s class="%s">%s</a>' % (esc(path), current, esc(css), esc(label))

    def layout(self, path, title, description, body, nav='', schema=None, noindex=False):
        indexing = not (self.preview or noindex)
        links = []
        if self.articles:
            links += [self.link('/articles/', '아티클', nav == 'articles'), self.link('/topics/', '주제별 보기', nav == 'topics')]
        else:
            links += [self.link('/#topics', '탐구하는 주제')]
        links += [self.link('/about/', '소개', nav == 'about'), self.link(self.settings['homepage'], '공식 홈페이지 ↗', css='external')]
        robots = '<meta name="robots" content="noindex, follow">' if not indexing else '<meta name="robots" content="index, follow, max-image-preview:large">'
        canonical = '<link rel="canonical" href="%s">' % esc(self.canonical(path)) if not self.preview and path != '/404.html' else ''
        structured = '<script type="application/ld+json">%s</script>' % json_script(schema) if schema and indexing else ''
        banner = ''
        if self.preview:
            banner = '<div class="preview-banner"><strong>로컬 미리보기</strong><span>미발행 글 포함 · 검색 제외</span></div>'
        # Cloudflare Web Analytics, production only so local previews are not counted.
        token = self.settings.get('analyticsToken')
        analytics = '' if self.preview or not token else '<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="%s"></script>' % esc(json.dumps({'token': token}))
        document = '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title><meta name="description" content="%(description)s">%(robots)s%(canonical)s
<meta property="og:type" content="%(ogtype)s"><meta property="og:locale" content="ko_KR"><meta property="og:site_name" content="노른자랩">
<meta property="og:title" content="%(title)s"><meta property="og:description" content="%(description)s"><meta property="og:url" content="%(url)s">
<meta name="theme-color" content="#F5B800"><link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="노른자랩 RSS" href="/feed.xml">
<link rel="stylesheet" href="/assets/css/site.css"><script src="/assets/js/site.js" defer></script>%(schema)s</head>
<body><a class="skip-link" href="#main">본문으로 이동</a>%(banner)s
<header class="site-header"><div class="container header-inner">%(brand)s<nav aria-label="주요 메뉴">%(links)s</nav></div></header>
<main id="main" tabindex="-1">%(body)s</main>
<footer class="site-footer"><div class="container footer-inner"><div>%(brand)s<p>소프트웨어 품질을 설계하는 기술.</p></div><nav aria-label="하단 메뉴"><a href="/editorial-policy/">편집·AI 활용 원칙</a><a href="/feed.xml">RSS</a><a href="%(homepage)s">noleunja.com ↗</a></nav><p class="footer-note">Software Quality Engineering<br>생각을 검증하고, 품질을 개선합니다.</p></div></footer>
%(analytics)s</body></html>''' % {
            'title': esc(title), 'description': esc(description), 'robots': robots, 'canonical': canonical,
            'schema': structured, 'brand': brand(), 'links': ''.join(links), 'body': body, 'banner': banner,
            'url': esc(self.canonical(path)), 'ogtype': 'article' if schema and any(node.get('@type') == 'BlogPosting' for node in schema.get('@graph', [])) else 'website',
            'homepage': esc(self.settings['homepage']), 'analytics': analytics,
        }
        target = self.output / (path.lstrip('/') + 'index.html' if path.endswith('/') else path.lstrip('/'))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(document, encoding='utf-8')
        if indexing and path != '/404.html':
            self.pages.append(path)

    def row(self, article):
        topic = self.settings['topics'][article['category']]['name']
        stamp = article['_published']
        date_html = '<time datetime="%s">%s</time>' % (esc(article['publishedAt']), stamp.strftime('%Y.%m.%d')) if stamp and article['status'] == 'published' and stamp <= datetime.now(timezone.utc) else '<span class="draft-label">검토용 초안</span>'
        return '<article class="article-row"><div class="row-topic">%s</div><div class="row-copy"><h3><a href="/articles/%s/">%s</a></h3><p>%s</p></div><div class="row-date">%s</div></article>' % (esc(topic), esc(article['slug']), esc(article['title']), esc(article['description']), date_html)

    def topics(self, cards=False):
        populated = {a['category'] for a in self.articles}
        result = []
        for key, topic in self.settings['topics'].items():
            if cards:
                title = self.link('/topics/%s/' % key, topic['name']) if key in populated else esc(topic['name'])
                status = '<span class="topic-status">%d편의 글</span>' % sum(a['category'] == key for a in self.articles) if key in populated else '<span class="topic-status">글 준비 중</span>'
                result.append('<article class="topic-card"><span class="topic-symbol" aria-hidden="true"></span><h3>%s</h3><p>%s</p>%s</article>' % (title, esc(topic['description']), status))
            else:
                result.append(self.link('/topics/%s/' % key, topic['name']) if key in populated else '<span>%s</span>' % esc(topic['name']))
        return ''.join(result)

    def home(self):
        figure = '<div class="quality-figure" role="img" aria-label="품질의 핵심을 중심으로 관찰·검증·개선을 연결한 도식"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="yolk-core"><span>품질의</span><strong>핵심을 찾다.</strong></div><span class="figure-label label-observe">관찰<small>문제를 정확하게</small></span><span class="figure-label label-verify">검증<small>근거를 분명하게</small></span><span class="figure-label label-improve">개선<small>변화를 지속하게</small></span></div>'
        cta = '/articles/' if self.articles else '#topics'
        label = '아티클 살펴보기' if self.articles else '탐구하는 주제 살펴보기'
        hero = '<section class="container hero"><div class="hero-copy"><p class="discipline">Software Quality Engineering</p><h1>소프트웨어 품질을<br>설계하는 기술.</h1><p class="hero-description">웹·모바일·앱의 품질 프로세스와 테스트 기법,<br>AI 활용과 QREL 개발의 고민을 기록합니다.</p><a class="button" href="%s">%s</a></div>%s</section>' % (cta, label, figure)
        topic_strip = '<div class="topic-strip"><div class="container topic-strip-inner"><span class="strip-label">탐구하는 주제</span>%s</div></div>' % self.topics()
        principles = '<aside class="principles"><span class="small-yolk" aria-hidden="true"></span><h2>좋은 품질 판단에는<br>좋은 근거가 필요합니다.</h2><p>방법뿐 아니라,<br>그 방법이 통하는 조건까지 설명합니다.</p><ul><li>주장에는 확인 가능한 근거를</li><li>예시에는 구체적인 적용 조건을</li><li>결론에는 한계와 다음 행동을</li></ul><a href="/editorial-policy/">노른자랩의 편집 원칙</a></aside>'
        featured = next((a for a in self.articles if a['slug'] == self.settings.get('featured')), None)
        if featured:
            left = '<div class="featured"><p class="section-label">먼저 읽을 글</p><span class="topic-label">%s</span><h2><a href="/articles/%s/">%s</a></h2><p>%s</p><a class="text-link" href="/articles/%s/">글 읽기</a></div>' % (esc(self.settings['topics'][featured['category']]['name']), esc(featured['slug']), esc(featured['title']), esc(featured['description']), esc(featured['slug']))
        else:
            left = '<div class="launch-note" id="first-article"><p class="section-label">기록의 시작</p><h2>첫 아티클을<br>준비하고 있습니다.</h2><p>오래 읽을 수 있는 품질 지식을 위해,<br>문제를 살피고 근거를 확인하며 글을 준비합니다.</p><a class="text-link" href="/about/">노른자랩 알아보기</a></div>'
        editorial = '<section class="container editorial-grid">%s%s</section>' % (left, principles)
        if self.articles:
            latest = '<section class="container article-section"><div class="section-heading"><h2>최근의 기록</h2><a class="text-link" href="/articles/">전체 아티클</a></div>%s</section>' % ''.join(self.row(a) for a in self.articles[:6])
        else:
            latest = ''
        topic_grid = '<section class="topics-section" id="topics"><div class="container"><div class="section-heading"><div><p class="section-label">노른자랩이 탐구하는 것</p><h2>품질을 바라보는 여섯 가지 관점.</h2></div></div><div class="topic-grid">%s</div></div></section>' % self.topics(cards=True)
        schema = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'WebSite', '@id': self.base + '/#website', 'name': '노른자랩', 'alternateName': 'NOLEUNJA LAB', 'url': self.base + '/', 'inLanguage': 'ko-KR'},
            {'@type': 'Organization', '@id': self.base + '/#organization', 'name': '노른자랩', 'alternateName': 'NOLEUNJA LAB', 'url': self.settings['homepage']},
        ]}
        self.layout('/', '노른자랩 — 소프트웨어 품질 엔지니어링', self.settings['description'], hero + topic_strip + editorial + latest + topic_grid, schema=schema, noindex=not self.articles)

    def listing(self, path, title, description, articles, intro='', nav='articles'):
        pages = (len(articles) + PAGE_SIZE - 1) // PAGE_SIZE
        for n in range(1, pages + 1):
            url = path if n == 1 else path + 'page/%d/' % n
            heading = title if n == 1 else '%s — %d페이지' % (title, n)
            items = articles[(n-1)*PAGE_SIZE:n*PAGE_SIZE]
            pagination = ''
            if pages > 1:
                links = []
                if n > 1:
                    links.append(self.link(path if n == 2 else path + 'page/%d/' % (n-1), '이전'))
                links.append('<span aria-current="page">%d / %d 페이지</span>' % (n, pages))
                if n < pages:
                    links.append(self.link(path + 'page/%d/' % (n+1), '다음'))
                pagination = '<nav class="pagination" aria-label="목록 페이지">%s</nav>' % ''.join(links)
            lead = intro if n == 1 else '<p><a href="%s">%s 처음으로</a></p>' % (esc(path), esc(title))
            body = '<div class="container page-heading"><p class="section-label">%s</p><h1>%s</h1><p>%s</p></div><section class="container listing"><div class="hub-intro">%s</div><p class="list-count">전체 %d편</p>%s%s</section>' % ('주제별 기록' if nav == 'topics' else '노른자랩의 기록', esc(heading), esc(description), lead, len(articles), ''.join(self.row(a) for a in items), pagination)
            self.layout(url, heading + ' — 노른자랩', description, body, nav=nav)

    def article(self, a):
        path = '/articles/%s/' % a['slug']
        topic = self.settings['topics'][a['category']]
        author = self.settings['authors'].get(a.get('author'))
        draft = a['status'] != 'published' or not a['_published'] or a['_published'] > datetime.now(timezone.utc)
        breadcrumbs = '<nav class="breadcrumbs" aria-label="현재 위치"><a href="/">홈</a><span aria-hidden="true">/</span><a href="/topics/%s/">%s</a><span aria-current="page">현재 글</span></nav>' % (esc(a['category']), esc(topic['name']))
        heading = '<header class="article-heading">%s%s<h1 id="article-title">%s</h1><p class="article-deck">%s</p><div class="article-meta">' % (breadcrumbs, '<p class="draft-label">검토용 초안 · 발행 전</p>' if draft else '', esc(a['title']), esc(a['description']))
        heading += '<span>%s</span>' % esc(' · '.join(a['platforms']))
        heading += '<span>작성: %s</span>' % (self.link('/authors/%s/' % a['author'], author['name']) if author else '작성 책임 주체 확인 전')
        if not draft:
            heading += '<span>발행 <time datetime="%s">%s</time></span>' % (esc(a['publishedAt']), a['_published'].strftime('%Y.%m.%d'))
        if a.get('modifiedAt'):
            heading += '<span>수정 <time datetime="%s">%s</time></span>' % (esc(a['modifiedAt']), timestamp(a['modifiedAt']).strftime('%Y.%m.%d'))
        heading += '</div></header>'
        toc = '<aside class="toc"><nav aria-label="글 목차"><h2>이 글의 내용</h2><a href="#answer-title">핵심 답변</a>%s<a href="#references">참고 자료</a></nav></aside>' % ''.join('<a href="#%s" class="toc-%s">%s</a>' % (esc(identifier), level, esc(label)) for level, identifier, label in a['_headings'])
        answer = '<section class="answer-box" aria-labelledby="answer-title"><h2 id="answer-title">핵심 답변</h2><p>%s</p><dl><dt>대상 독자</dt><dd>%s</dd><dt>적용 범위</dt><dd>%s</dd></dl></section>' % (esc(a['summary']), esc(a['audience']), esc(a['scope']))
        sources = '<section class="references" aria-labelledby="references"><h2 id="references">참고 자료</h2><ol>%s</ol></section>' % ''.join('<li><a href="%s">%s</a><p>%s</p><small>자료 확인: %s</small></li>' % (esc(s['url']), esc(s['title']), esc(s['supports']), esc(s['accessedAt'])) for s in a['sources'])
        ai = a['aiAssistance']
        if draft:
            review = '사람의 사실 확인과 편집 검토 전인 초안입니다. 실제 발행 글이 아닙니다.'
        else:
            reviewer = a['reviewer']
            label = {'self': '자체 검토', 'peer': '별도 검토', 'ai': 'AI 검토'}[reviewer['mode']]
            review = '%s: %s. 확인 범위: %s. 검토일: %s.' % (label, reviewer['name'], reviewer['scope'], timestamp(a['reviewedAt']).strftime('%Y.%m.%d'))
            if reviewer['mode'] == 'ai':
                review += ' 사람의 별도 검토는 수행하지 않았습니다.'
        human_note = '<p>사람이 확인한 범위: %s</p>' % esc(ai['humanReview']) if not draft and a['reviewer']['mode'] != 'ai' else ''
        note = '<footer class="article-notes"><section id="ai-note"><h2>작성·AI 활용 안내</h2><p>%s</p><p>%s</p></section>%s</footer>' % (esc(('AI 활용: ' if ai['used'] else 'AI 미사용: ') + ai['tasks']), esc(review), human_note)
        if a.get('changeLog'):
            note += '<section class="change-log"><h2>수정 이력</h2><ul>%s</ul></section>' % ''.join('<li>%s — %s</li>' % (esc(c['date']), esc(c['summary'])) for c in a['changeLog'])
        if author:
            note += '<div class="author-note" id="author-note"><span class="small-yolk" aria-hidden="true"></span><div><strong>%s</strong><p>%s</p></div></div>' % (self.link('/authors/%s/' % a['author'], author['name']), esc(author['description']))
        by_slug = {item['slug']: item for item in self.articles}
        related = [by_slug[s] for s in a.get('relatedArticles', []) if s in by_slug]
        related_html = '<aside class="related" id="related" aria-label="관련 글"><h2>이어 읽을 글</h2>%s</aside>' % ''.join(self.row(item) for item in related) if related else ''
        body = '<div class="container article-container">%s<article aria-labelledby="article-title"><div class="article-summary prose">%s</div><div class="reading-layout">%s<div class="reading-content"><div class="prose">%s%s%s</div>%s</div></div></article></div>' % (heading, answer, toc, a['_body'], sources, note, related_html)
        schema = None
        if not draft:
            posting = {'@type': 'BlogPosting', 'headline': a['title'], 'description': a['description'], 'mainEntityOfPage': self.canonical(path), 'inLanguage': 'ko-KR', 'datePublished': a['publishedAt'],
                      'author': {'@type': author['type'], 'name': author['name'], 'url': self.canonical('/authors/%s/' % a['author'])},
                      'publisher': {'@type': 'Organization', 'name': '노른자랩', 'url': self.settings['homepage']}}
            if a.get('modifiedAt'):
                posting['dateModified'] = a['modifiedAt']
            schema = {'@context': 'https://schema.org', '@graph': [posting, {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i, 'name': label, 'item': self.canonical(url)}
                for i, (label, url) in enumerate([('홈', '/'), (topic['name'], '/topics/%s/' % a['category']), (a['title'], path)], 1)]}]}
        self.layout(path, a['title'] + ' — 노른자랩', a['description'], body, nav='articles', schema=schema, noindex=draft)

    def information(self):
        about = '<p class="section-label">NOLEUNJA LAB</p><h1>품질을 함께 고민하는<br>노른자랩입니다.</h1><p class="lead">Software Quality Engineering.<br>소프트웨어 품질을 설계하고 검증하는 지식과 방법을 기록합니다.</p><section><h2>무엇을 다루나요?</h2><p>웹·모바일·앱의 품질 프로세스, 테스트 방법론과 기법, 자동화·API, AI 활용, 비기능 품질을 다룹니다. QREL을 만들며 내린 판단과 고민도 함께 기록합니다.</p></section><section><h2>누구를 위한 기록인가요?</h2><p>품질 문제를 해결하는 QA·QE 엔지니어, 개발자, 품질 책임자와 기술 의사결정자를 위한 블로그입니다.</p></section><section><h2>방법과 조건을 함께 설명합니다.</h2><p>한 가지 방법이 모든 상황에 통하지는 않습니다. 왜 선택했는지, 어디까지 확인했는지, 무엇을 더 살펴봐야 하는지 함께 설명하겠습니다.</p><a href="/editorial-policy/">편집·AI 활용 원칙 읽기</a></section><section id="privacy"><h2>개인정보 안내</h2><p>이 블로그는 회원가입, 댓글, 문의 양식을 운영하지 않으며 이름·이메일 같은 개인정보를 수집하지 않습니다.</p><p>방문 통계에는 쿠키를 사용하지 않는 Cloudflare Web Analytics를 사용합니다. 페이지 조회 수, 유입 경로, 국가, 기기·브라우저 종류를 집계된 형태로만 확인하며, 개별 방문자를 식별하거나 추적하지 않습니다. 광고나 마케팅 목적의 추적 도구는 사용하지 않습니다.</p><p>사이트는 GitHub Pages로 제공되며, 호스팅 과정에서 GitHub가 보안 목적으로 접속 기록을 처리할 수 있습니다.</p></section><section><h2>공식 홈페이지</h2><p>노른자랩의 공식 홈페이지는 <a href="%s">noleunja.com</a>입니다. 이곳은 소프트웨어 품질에 관한 지식과 경험을 나누는 기술 블로그입니다.</p></section>' % esc(self.settings['homepage'])
        self.layout('/about/', '노른자랩 소개 — 노른자랩', '소프트웨어 품질을 설계하는 노른자랩의 전문 분야와 블로그를 소개합니다.', '<div class="container information prose">%s</div>' % about, nav='about')
        policy = '<p class="section-label">노른자랩의 편집 원칙</p><h1>근거와 조건을<br>함께 남깁니다.</h1><p class="lead">글을 읽는 사람이 판단할 수 있도록,<br>작성 과정과 확인한 범위를 설명합니다.</p><section><h2>AI는 초안을 돕고, 발행에는 검토가 필요합니다.</h2><p>AI를 구조 정리, 초안 작성, 자료 대조와 교정 등에 활용할 수 있습니다. 글마다 실제 사용·검토 범위를 표시하며, AI 검토로 게시한 글은 그 사실과 사람의 별도 검토 여부를 분명하게 안내합니다.</p></section><section><h2>주장에는 확인 가능한 근거를 붙입니다.</h2><p>공식 자료와 원문을 확인하고, 직접 실험한 내용은 환경과 절차를 설명합니다. 실행하지 않은 코드와 측정하지 않은 수치를 검증된 결과처럼 표현하지 않습니다.</p></section><section><h2>사실과 예시, 계획과 결과를 구분합니다.</h2><p>설명을 위한 예시는 실제 사례와 구분합니다. QREL 개발기는 설계 의도, 구현 상태, 검증한 결과를 나누어 설명하고, 공개할 수 있는 범위에서 경험을 공유합니다.</p></section><section><h2>작성자와 검토 정보를 정확히 표시합니다.</h2><p>실제 작성 책임 주체와 사람의 자체·별도 검토 또는 AI 검토 여부를 기록합니다. AI만 확인한 결과에 사람 검토 완료 표시를 붙이지 않습니다. 게시 지시와 명시한 검토를 거치지 않은 초안은 운영 사이트에 발행하지 않습니다.</p></section><section><h2>의미 있는 수정은 이력으로 남깁니다.</h2><p>근거와 설명이 바뀌면 실제 수정일과 변경 내용을 기록합니다. 최초 발행일을 바꾸어 새 글처럼 보이게 하지 않습니다.</p></section><section><h2>오류 제보</h2><p>글에 오류가 있으면 해당 글의 URL과 문제가 되는 설명, 참고할 수 있는 근거를 함께 알려 주세요. 연락 경로는 <a href="%s">공식 홈페이지</a>에서 확인할 수 있습니다.</p></section>' % esc(self.settings['homepage'])
        self.layout('/editorial-policy/', '편집·AI 활용 원칙 — 노른자랩', '노른자랩의 AI 활용, 근거 확인, 작성·검토 정보와 수정 원칙입니다.', '<div class="container information prose">%s</div>' % policy)
        self.layout('/404.html', '페이지를 찾을 수 없습니다 — 노른자랩', '주소를 확인하거나 노른자랩 홈에서 글을 찾아보세요.', '<div class="container error-page"><span class="error-number">404</span><h1>이 페이지는<br>찾을 수 없습니다.</h1><p>주소가 바뀌었거나 아직 공개되지 않은 페이지입니다.</p><a class="button" href="/">노른자랩 홈으로</a></div>', noindex=True)

    def render(self):
        self.home()
        self.information()
        if self.articles:
            self.listing('/articles/', '아티클', '품질을 정의하고, 검증하고, 개선하는 생각과 방법을 모읍니다.', self.articles)
            self.layout('/topics/', '주제별 보기 — 노른자랩', '노른자랩이 탐구하는 소프트웨어 품질의 여섯 가지 관점입니다.', '<div class="container page-heading"><p class="section-label">탐구하는 주제</p><h1>품질을 바라보는<br>여섯 가지 관점.</h1><p>문제에 맞는 관점에서, 필요한 글을 찾아보세요.</p></div><div class="container topic-grid topics-index">%s</div>' % self.topics(cards=True), nav='topics')
        for key, topic in self.settings['topics'].items():
            articles = [a for a in self.articles if a['category'] == key]
            if articles:
                intro = '<h2>이 주제에서 다루는 것</h2><p>%s</p>' % esc(topic['details'])
                self.listing('/topics/%s/' % key, topic['name'], topic['description'], articles, intro=intro, nav='topics')
        for key, author in self.settings['authors'].items():
            articles = [a for a in self.articles if a.get('author') == key]
            if articles:
                self.listing('/authors/%s/' % key, author['name'], author['description'], articles,
                             intro='<p>%s · 실제 작성 책임 주체로 등록된 글의 목록입니다.</p>' % ('조직 작성자' if author['type'] == 'Organization' else '작성자'))
        for a in self.articles:
            self.article(a)
            for name in a.get('assets', []):
                target = self.output / 'assets' / 'articles' / a['slug'] / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(a['_source'] / 'assets' / name, target)
        self.xml()

    def xml(self):
        ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
        ET.register_namespace('', ns)
        sitemap = ET.Element('{%s}urlset' % ns)
        by_path = {'/articles/%s/' % a['slug']: a for a in self.articles}
        for path in sorted(self.pages):
            node = ET.SubElement(sitemap, '{%s}url' % ns)
            ET.SubElement(node, '{%s}loc' % ns).text = self.canonical(path)
            if path in by_path:
                a = by_path[path]
                ET.SubElement(node, '{%s}lastmod' % ns).text = a.get('modifiedAt') or a['publishedAt']
        ET.ElementTree(sitemap).write(self.output / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
        rss = ET.Element('rss', version='2.0')
        channel = ET.SubElement(rss, 'channel')
        for key, value in [('title', '노른자랩'), ('link', self.base + '/'), ('description', self.settings['description']), ('language', 'ko-KR')]:
            ET.SubElement(channel, key).text = value
        if not self.preview:
            for a in self.articles[:20]:
                item = ET.SubElement(channel, 'item')
                url = self.canonical('/articles/%s/' % a['slug'])
                for key, value in [('title', a['title']), ('link', url), ('description', a['description']), ('pubDate', format_datetime(a['_published']))]:
                    ET.SubElement(item, key).text = value
                ET.SubElement(item, 'guid', isPermaLink='true').text = url
        ET.ElementTree(rss).write(self.output / 'feed.xml', encoding='utf-8', xml_declaration=True)
        robots = 'User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % self.base
        (self.output / 'robots.txt').write_text('User-agent: *\nDisallow: /\n' if self.preview else robots, encoding='utf-8')
        if not self.preview:
            (self.output / 'CNAME').write_text(urlsplit(self.base).hostname + '\n', encoding='utf-8')


class LinkCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.h1 = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids.append(values['id'])
        if tag == 'h1':
            self.h1 += 1
        for key in ('href', 'src'):
            if key in values:
                self.links.append(values[key])


def check_links(output):
    output = Path(output)
    pages = {}
    for path in output.rglob('*.html'):
        parser = LinkCheck()
        parser.feed(path.read_text(encoding='utf-8'))
        require(parser.h1 == 1, '각 페이지에는 H1이 하나 필요합니다: ' + str(path))
        require(len(parser.ids) == len(set(parser.ids)), '중복 ID: ' + str(path))
        pages[path.resolve()] = parser
    for path, parser in pages.items():
        for link in parser.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (output / unquote(url.path).lstrip('/')) if url.path.startswith('/') else (path.parent / unquote(url.path))
            if not url.path:
                target = path
            elif url.path.endswith('/'):
                target = target / 'index.html'
            target = target.resolve()
            require(target.is_relative_to(output.resolve()) and target.is_file(), '없는 내부 링크: %s → %s' % (path.name, link))
            if url.fragment:
                require(target in pages and unquote(url.fragment) in pages[target].ids, '없는 앵커: ' + link)
    return len(pages)


def copy_shared_assets(output):
    common = ROOT / 'assets'
    require(common.is_dir() and not common.is_symlink(), '공통 자산은 일반 디렉터리여야 합니다.')
    for entry in common.rglob('*'):
        require(not entry.is_symlink(), '공통 자산에 심볼릭 링크를 사용할 수 없습니다.')
        if entry.is_file():
            require(entry.relative_to(common).as_posix() in SHARED_ASSETS, '공개 목록에 없는 공통 자산: ' + str(entry))
    for name in sorted(SHARED_ASSETS):
        source = common / name
        require(source.is_file(), '필수 공통 자산이 없습니다: ' + name)
        target = output / 'assets' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)


def build(source, output, preview=False):
    source, output = Path(source).resolve(), Path(output).absolute()
    require(not output.is_symlink(), '출력 경로에 심볼릭 링크를 사용할 수 없습니다.')
    require(not source.is_relative_to(output.resolve()) and not output.resolve().is_relative_to(source), '원본과 출력 디렉터리를 분리하세요.')
    settings = read_json(source / 'site.json')
    require(isinstance(settings, dict) and set(settings['topics']) == TOPIC_IDS, '6개 주제 ID를 확인하세요.')
    safe_url(settings['url'], external=True)
    require(urlsplit(settings['url']).scheme == 'https' and urlsplit(settings['url']).path == '' and not urlsplit(settings['url']).query and not urlsplit(settings['url']).fragment, '사이트 URL은 경로 없는 HTTPS origin입니다.')
    safe_url(settings['homepage'], external=True)
    for key, author in settings['authors'].items():
        require(ID.fullmatch(key) and author.get('type') in {'Person', 'Organization'} and text(author.get('name')) and text(author.get('description')), '작성자 설정을 확인하세요.')
    articles = load_articles(source, settings, preview)
    if output.exists():
        require((output / '.build-output').is_file(), '빌드 산출물 표시가 없는 디렉터리는 덮어쓰지 않습니다: ' + str(output))
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix='.%s-build-' % output.name, dir=output.parent))
    backup = staging.with_name(staging.name + '-previous')
    try:
        copy_shared_assets(staging)
        site = Site(staging, settings, articles, preview)
        site.render()
        count = check_links(staging)
        (staging / '.build-output').write_text('NOLEUNJA LAB generated output\n', encoding='utf-8')
        if output.exists():
            output.rename(backup)
        try:
            staging.rename(output)
        except OSError:
            if backup.exists():
                backup.rename(output)
            raise
        if backup.exists():
            shutil.rmtree(backup)
        return {'articles': len(articles), 'pages': count, 'preview': preview}
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def main():
    parser = argparse.ArgumentParser(description='노른자랩 정적 블로그 생성')
    parser.add_argument('--preview', action='store_true', help='미발행 글을 별도 preview/에 포함')
    args = parser.parse_args()
    try:
        result = build(ROOT / 'content', ROOT / ('preview' if args.preview else 'site'), args.preview)
    except (BuildError, OSError, KeyError, TypeError) as error:
        parser.exit(1, '빌드 실패: %s\n' % error)
    print('%s: 글 %d개, HTML %d개 — %s' % ('미리보기' if args.preview else '운영 빌드', result['articles'], result['pages'], 'preview/' if args.preview else 'site/'))


if __name__ == '__main__':
    main()
