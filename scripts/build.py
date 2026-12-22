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
RESERVED_IDS = {'main', 'article-title', 'answer-title', 'article-toc', 'references', 'author-note', 'related'}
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


class Shape(HTMLParser):
    """Tag and attribute sequence of a body, ignoring text, so a translation keeps the original structure."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items = []

    def handle_starttag(self, tag, attrs):
        self.items.append((tag, tuple(sorted((k, '' if k in {'alt', 'aria-label'} else v) for k, v in attrs))))


def shape(body):
    parser = Shape()
    parser.feed(body)
    parser.close()
    return parser.items


def english_settings(source, settings):
    en = read_json(source / 'en' / 'site.json')
    merged = json.loads(json.dumps(settings))
    require(text(en.get('description')), '영문 사이트 설명이 필요합니다.')
    merged['description'] = en['description']
    for key in TOPIC_IDS:
        topic = en.get('topics', {}).get(key, {})
        require(all(text(topic.get(k)) for k in ('name', 'description', 'details')), '영문 주제 설정을 확인하세요: ' + key)
        merged['topics'][key] = {k: topic[k] for k in ('name', 'description', 'details')}
    for key in settings['authors']:
        author = en.get('authors', {}).get(key, {})
        require(text(author.get('name')) and text(author.get('description')), '영문 작성자 설정을 확인하세요: ' + key)
        merged['authors'][key].update(name=author['name'], description=author['description'])
    return merged


def load_translations(source, articles, only=None):
    """English overlays in content/en/articles/<slug>/; only articles already published in Korean are used."""
    root = source / 'en' / 'articles'
    require(not root.is_symlink(), '영문 글 디렉터리에 심볼릭 링크를 사용할 수 없습니다.')
    if not root.is_dir():
        return []
    by_slug = {a['slug']: a for a in articles}
    result = []
    for directory in sorted(root.glob('*')):
        require(directory.is_dir() and not directory.is_symlink(), '영문 글 원본은 일반 디렉터리여야 합니다.')
        original = by_slug.get(directory.name)
        if not original or (only and directory.name not in only):
            continue
        slug = directory.name
        meta = read_json(directory / 'meta.json')
        require(meta.get('slug') == slug, '영문 slug와 디렉터리가 일치해야 합니다: ' + slug)
        for field in ('title', 'description', 'audience', 'question', 'summary', 'scope'):
            require(text(meta.get(field)), '%s: 영문 %s가 필요합니다.' % (slug, field))
        require(isinstance(meta.get('topics'), list) and len(meta['topics']) == len(original['topics']) and all(text(t) for t in meta['topics']), '영문 세부 주제 수가 원문과 달라요: ' + slug)
        sources = meta.get('sources')
        require(isinstance(sources, list) and len(sources) == len(original['sources']) and all(isinstance(s, dict) and text(s.get('title')) and text(s.get('supports')) for s in sources), '영문 출처 수가 원문과 다릅니다: ' + slug)
        changes = meta.get('changeLog', [])
        require(isinstance(changes, list) and len(changes) == len(original.get('changeLog', [])) and all(text(c) for c in changes), '영문 수정 이력 수가 원문과 다릅니다: ' + slug)
        body_path = directory / 'body.html'
        require(body_path.is_file() and not body_path.is_symlink(), '일반 영문 body.html 파일이 필요합니다: ' + slug)
        body = body_path.read_text(encoding='utf-8')
        require(not re.search(r'\{\{|\}\}', body + json.dumps(meta)), '영문 원고에 자리표시자가 있습니다: ' + slug)
        parser = BodyCheck()
        parser.feed(body)
        parser.close()
        parser.finish()
        require(shape(body) == shape(original['_body'].replace('href="/articles/', 'href="/en/articles/')), '영문 본문의 태그·ID·링크 구조가 원문과 다릅니다: ' + slug)
        translated = dict(original)
        translated.update({k: meta[k] for k in ('title', 'description', 'audience', 'question', 'summary', 'scope', 'topics')})
        translated['sources'] = [dict(o, title=t['title'], supports=t['supports']) for o, t in zip(original['sources'], sources)]
        if changes:
            translated['changeLog'] = [dict(o, summary=c) for o, c in zip(original['changeLog'], changes)]
        translated.update(_body=body, _headings=parser.headings)
        result.append(translated)
    result.sort(key=lambda a: (-(a['_published'].timestamp() if a['_published'] else 0), a['slug']))
    return result


PLATFORMS_EN = {'웹': 'Web', '모바일 웹': 'Mobile web', 'Android 앱': 'Android app', 'iOS 앱': 'iOS app', '데스크톱 앱': 'Desktop app', '플랫폼 공통': 'All platforms'}
UI = {
    'ko': {
        'prefix': '', 'html': 'ko', 'locale': 'ko_KR', 'inLanguage': 'ko-KR', 'name': '노른자랩', 'home_label': '노른자랩 홈',
        'articles': '아티클', 'topics': '주제별 보기', 'explore': '탐구하는 주제', 'about': '소개', 'homepage': '공식 홈페이지 ↗',
        'switch': 'English', 'switch_lang': 'en', 'skip': '본문으로 이동', 'main_nav': '주요 메뉴', 'footer_nav': '하단 메뉴',
        'tagline': '소프트웨어 품질을 설계하는 기술.', 'footer_note': '생각을 검증하고, 품질을 개선합니다.',
        'preview': '<strong>로컬 미리보기</strong><span>미발행 글 포함 · 검색 제외</span>', 'draft': '검토용 초안',
        'count': '%d편의 글', 'soon': '글 준비 중',
        'figure': '<div class="quality-figure" role="img" aria-label="품질의 핵심을 중심으로 관찰·검증·개선을 연결한 도식"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="yolk-core"><span>품질의</span><strong>핵심을 찾다.</strong></div><span class="figure-label label-observe">관찰<small>문제를 정확하게</small></span><span class="figure-label label-verify">검증<small>근거를 분명하게</small></span><span class="figure-label label-improve">개선<small>변화를 지속하게</small></span></div>',
        'cta': '아티클 살펴보기', 'cta_empty': '탐구하는 주제 살펴보기',
        'hero': '<h1>소프트웨어 품질을<br>설계하는 기술.</h1><p class="hero-description">웹·모바일·앱의 품질 프로세스와 테스트 기법,<br>AI 활용과 QREL 개발의 고민을 기록합니다.</p>',
        'principles': '<h2>좋은 품질 판단에는<br>좋은 근거가 필요합니다.</h2><p>방법뿐 아니라,<br>그 방법이 통하는 조건까지 설명합니다.</p><ul><li>주장에는 확인 가능한 근거를</li><li>예시에는 구체적인 적용 조건을</li><li>결론에는 한계와 다음 행동을</li></ul>',
        'featured': '먼저 읽을 글', 'read': '글 읽기',
        'launch': '<p class="section-label">기록의 시작</p><h2>첫 아티클을<br>준비하고 있습니다.</h2><p>오래 읽을 수 있는 품질 지식을 위해,<br>문제를 살피고 근거를 확인하며 글을 준비합니다.</p><a class="text-link" href="%s">노른자랩 알아보기</a>',
        'latest': '최근의 기록', 'all': '전체 아티클', 'grid_label': '노른자랩이 탐구하는 것', 'grid_title': '품질을 바라보는 여섯 가지 관점.',
        'home_title': '노른자랩 — 소프트웨어 품질 엔지니어링', 'suffix': ' — 노른자랩',
        'page_n': '%s — %d페이지', 'prev': '이전', 'next': '다음', 'page_of': '%d / %d 페이지', 'pages_nav': '목록 페이지', 'back_first': '%s 처음으로',
        'topic_records': '주제별 기록', 'records': '노른자랩의 기록', 'total': '전체 %d편',
        'here': '현재 위치', 'home': '홈', 'current': '현재 글', 'draft_full': '검토용 초안 · 발행 전', 'by': '작성: %s', 'no_author': '작성 책임 주체 확인 전',
        'published': '발행', 'modified': '수정', 'toc_nav': '글 목차', 'toc': '이 글의 내용', 'answer': '핵심 답변', 'refs': '참고 자료',
        'audience': '대상 독자', 'scope': '적용 범위', 'checked': '자료 확인: %s', 'changes': '수정 이력', 'related_label': '관련 글', 'related': '이어 읽을 글',
        'about_title': '노른자랩 소개 — 노른자랩', 'about_desc': '소프트웨어 품질을 설계하는 노른자랩의 전문 분야와 블로그를 소개합니다.',
        'about_body': ('<p class="section-label">NOLEUNJA LAB</p><h1>품질을 함께 고민하는<br>노른자랩입니다.</h1><p class="lead">Software Quality Engineering.<br>소프트웨어 품질을 설계하고 검증하는 지식과 방법을 기록합니다.</p><section><h2>무엇을 다루나요?</h2><p>웹·모바일·앱의 품질 프로세스, 테스트 방법론과 기법, 자동화·API, AI 활용, 비기능 품질을 다룹니다. QREL을 만들며 내린 판단과 고민도 함께 기록합니다.</p></section>'
            '<section><h2>누구를 위한 기록인가요?</h2><p>품질 문제를 해결하는 QA·QE 엔지니어, 개발자, 품질 책임자와 기술 의사결정자를 위한 블로그입니다.</p></section>'
            '<section><h2>방법과 조건을 함께 설명합니다.</h2><p>한 가지 방법이 모든 상황에 통하지는 않습니다. 왜 선택했는지, 어디까지 확인했는지, 무엇을 더 살펴봐야 하는지 함께 설명하겠습니다.</p></section>'
            '<section id="privacy"><h2>개인정보 안내</h2><p>이 블로그는 회원가입, 댓글, 문의 양식을 운영하지 않으며 이름·이메일 같은 개인정보를 수집하지 않습니다.</p>'
            '<p>방문 통계에는 쿠키를 사용하지 않는 Cloudflare Web Analytics를 사용합니다. 페이지 조회 수, 유입 경로, 국가, 기기·브라우저 종류를 집계된 형태로만 확인하며, 개별 방문자를 식별하거나 추적하지 않습니다. 광고나 마케팅 목적의 추적 도구는 사용하지 않습니다.</p>'
            '<p>사이트는 Cloudflare Pages로 제공됩니다. 접속 국가에 맞는 언어를 보여주기 위해 국가 정보를 확인하지만 저장하지 않으며, 언어를 직접 바꾸면 그 선택만 쿠키(lang)에 1년간 저장합니다.</p></section>'
            '<section><h2>공식 홈페이지</h2><p>노른자랩의 공식 홈페이지는 <a href="%s">noleunja.com</a>입니다. 이곳은 소프트웨어 품질에 관한 지식과 경험을 나누는 기술 블로그입니다.</p></section>'),
        'list_title': '아티클', 'list_desc': '품질을 정의하고, 검증하고, 개선하는 생각과 방법을 모읍니다.',
        'topics_title': '주제별 보기 — 노른자랩', 'topics_desc': '노른자랩이 탐구하는 소프트웨어 품질의 여섯 가지 관점입니다.',
        'topics_head': '<p class="section-label">탐구하는 주제</p><h1>품질을 바라보는<br>여섯 가지 관점.</h1><p>문제에 맞는 관점에서, 필요한 글을 찾아보세요.</p>',
        'covers': '이 주제에서 다루는 것', 'author_intro': '%s · 실제 작성 책임 주체로 등록된 글의 목록입니다.', 'org_author': '조직 작성자', 'person_author': '작성자',
    },
    'en': {
        'prefix': '/en', 'html': 'en', 'locale': 'en_US', 'inLanguage': 'en-US', 'name': 'NOLEUNJA LAB', 'home_label': 'NOLEUNJA LAB home',
        'articles': 'Articles', 'topics': 'Topics', 'explore': 'Topics we explore', 'about': 'About', 'homepage': 'Company site ↗',
        'switch': '한국어', 'switch_lang': 'ko', 'skip': 'Skip to content', 'main_nav': 'Main menu', 'footer_nav': 'Footer menu',
        'tagline': 'Engineering software quality.', 'footer_note': 'Verify ideas, improve quality.',
        'preview': '<strong>Local preview</strong><span>Includes drafts · not indexed</span>', 'draft': 'Draft for review',
        'count': '%d articles', 'soon': 'Coming soon',
        'figure': '<div class="quality-figure" role="img" aria-label="Diagram linking observation, verification and improvement around the core of quality"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="yolk-core"><span>Quality,</span><strong>at its core.</strong></div><span class="figure-label label-observe">Observe<small>See the problem clearly</small></span><span class="figure-label label-verify">Verify<small>Make the evidence explicit</small></span><span class="figure-label label-improve">Improve<small>Make change last</small></span></div>',
        'cta': 'Browse articles', 'cta_empty': 'Explore our topics',
        'hero': '<h1>Engineering<br>software quality.</h1><p class="hero-description">Notes on quality processes and test techniques for web, mobile and apps,<br>on applying AI, and on building QREL.</p>',
        'principles': '<h2>Good quality decisions<br>need good evidence.</h2><p>We explain not only the method,<br>but the conditions under which it works.</p><ul><li>Verifiable evidence for every claim</li><li>Concrete conditions for every example</li><li>Limits and next steps for every conclusion</li></ul>',
        'featured': 'Start here', 'read': 'Read article',
        'launch': '<p class="section-label">Getting started</p><h2>Our first articles<br>are on the way.</h2><p>We take time to examine problems and check evidence<br>so the knowledge lasts.</p><a class="text-link" href="%s">About NOLEUNJA LAB</a>',
        'latest': 'Latest articles', 'all': 'All articles', 'grid_label': 'What we explore', 'grid_title': 'Six perspectives on quality.',
        'home_title': 'NOLEUNJA LAB — Software Quality Engineering', 'suffix': ' — NOLEUNJA LAB',
        'page_n': '%s — page %d', 'prev': 'Previous', 'next': 'Next', 'page_of': 'Page %d of %d', 'pages_nav': 'Pages', 'back_first': 'Back to the first page of %s',
        'topic_records': 'By topic', 'records': 'NOLEUNJA LAB articles', 'total': '%d articles',
        'here': 'Breadcrumb', 'home': 'Home', 'current': 'This article', 'draft_full': 'Draft for review · not published', 'by': 'By %s', 'no_author': 'Author not confirmed',
        'published': 'Published', 'modified': 'Updated', 'toc_nav': 'Table of contents', 'toc': 'In this article', 'answer': 'Key answer', 'refs': 'References',
        'audience': 'Audience', 'scope': 'Scope', 'checked': 'Accessed: %s', 'changes': 'Change log', 'related_label': 'Related articles', 'related': 'Read next',
        'about_title': 'About — NOLEUNJA LAB', 'about_desc': 'What NOLEUNJA LAB works on and what this software quality engineering blog covers.',
        'about_body': ('<p class="section-label">NOLEUNJA LAB</p><h1>Thinking about quality,<br>together.</h1><p class="lead">Software Quality Engineering.<br>We write about the knowledge and methods for designing and verifying software quality.</p><section><h2>What do we cover?</h2><p>Quality processes for web, mobile and apps, test methods and techniques, automation and APIs, applying AI, and non-functional quality. We also share the decisions we make while building QREL.</p></section>'
            '<section><h2>Who is it for?</h2><p>QA and QE engineers, developers, quality leads and technical decision-makers who solve quality problems.</p></section>'
            '<section><h2>Methods come with their conditions.</h2><p>No single method works everywhere. We explain why we chose an approach, how far we verified it, and what still needs a closer look.</p></section>'
            '<section id="privacy"><h2>Privacy</h2><p>This blog has no sign-up, comments or contact forms, and does not collect personal information such as names or email addresses.</p>'
            '<p>Visit statistics come from Cloudflare Web Analytics, which uses no cookies. We only see aggregated page views, referrers, countries and device or browser types, and we do not identify or track individual visitors. We use no advertising or marketing trackers.</p>'
            '<p>The site is served by Cloudflare Pages. Your country is checked, but not stored, to show a matching language; if you switch languages yourself, only that choice is stored in a cookie (lang) for one year.</p></section>'
            '<section><h2>Company site</h2><p>Our company site is <a href="%s">noleunja.com</a>. This is our engineering blog for sharing knowledge and experience about software quality.</p></section>'),
        'list_title': 'Articles', 'list_desc': 'Ideas and methods for defining, verifying and improving quality.',
        'topics_title': 'Topics — NOLEUNJA LAB', 'topics_desc': 'Six perspectives on software quality explored by NOLEUNJA LAB.',
        'topics_head': '<p class="section-label">Topics we explore</p><h1>Six perspectives<br>on quality.</h1><p>Start from the perspective that fits your problem.</p>',
        'covers': 'What this topic covers', 'author_intro': '%s · Articles this author is accountable for.', 'org_author': 'Organization', 'person_author': 'Author',
    },
}


def brand(t):
    return '<a class="brand" href="%s/" aria-label="%s"><span class="brand-mark" aria-hidden="true"></span><span>노른자랩<small>NOLEUNJA LAB</small></span></a>' % (t['prefix'], esc(t['home_label']))


class Site:
    def __init__(self, output, settings, articles, preview, lang='ko'):
        self.output, self.settings, self.articles, self.preview = output, settings, articles, preview
        self.t = UI[lang]
        self.prefix = self.t['prefix']
        self.base = settings['url']
        self.pages = []
        self.other = None

    def p(self, path):
        return self.prefix + path

    def canonical(self, path):
        return self.base + path

    def has(self, path):
        """Whether this language renders the unprefixed path (page 1 of listings only)."""
        parts = path.strip('/').split('/')
        if path in ('/', '/about/'):
            return True
        if '/page/' in path:
            return False
        if parts[0] in ('articles', 'topics') and len(parts) == 1:
            return bool(self.articles)
        key = parts[1] if len(parts) > 1 else None
        return {'articles': {a['slug'] for a in self.articles}, 'topics': {a['category'] for a in self.articles},
                'authors': {a.get('author') for a in self.articles}}.get(parts[0], set()).__contains__(key)

    def link(self, path, label, active=False, css=''):
        current = ' aria-current="page"' if active else ''
        return '<a href="%s"%s class="%s">%s</a>' % (esc(path), current, esc(css), esc(label))

    def layout(self, path, title, description, body, nav='', schema=None, noindex=False):
        t = self.t
        indexing = not (self.preview or noindex)
        bare = path[len(self.prefix):] if path.startswith(self.prefix + '/') else path
        links = []
        if self.articles:
            links += [self.link(self.p('/articles/'), t['articles'], nav == 'articles'), self.link(self.p('/topics/'), t['topics'], nav == 'topics')]
        else:
            links += [self.link(self.p('/#topics'), t['explore'])]
        links += [self.link(self.p('/about/'), t['about'], nav == 'about'), self.link(self.settings['homepage'], t['homepage'], css='external')]
        alternates = ''
        twin = self.other and self.other.has(bare) and path != '/404.html'
        # The root redirects by country, so switching to the other home goes through ?lang= to store the choice.
        target = self.other.p(bare) if twin and bare != '/' else '/?lang=' + t['switch_lang']
        links.append('<a href="%s" hreflang="%s" lang="%s" class="lang-switch">%s</a>' % (esc(target), t['switch_lang'], t['switch_lang'], esc(t['switch'])))
        if twin and indexing:
            ko, en = (path, self.other.p(bare)) if self.prefix == '' else (self.other.p(bare), path)
            alternates = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (code, esc(self.canonical(url))) for code, url in (('ko', ko), ('en', en), ('x-default', ko)))
        robots = '<meta name="robots" content="noindex, follow">' if not indexing else '<meta name="robots" content="index, follow, max-image-preview:large">'
        if indexing and path == '/' and self.settings.get('naverVerification'):
            robots += '<meta name="naver-site-verification" content="%s">' % esc(self.settings['naverVerification'])
        canonical = '<link rel="canonical" href="%s">' % esc(self.canonical(path)) if not self.preview and path != '/404.html' else ''
        structured = '<script type="application/ld+json">%s</script>' % json_script(schema) if schema and indexing else ''
        banner = '<div class="preview-banner">%s</div>' % t['preview'] if self.preview else ''
        # Cloudflare Web Analytics, production only so local previews are not counted.
        token = self.settings.get('analyticsToken')
        analytics = '' if self.preview or not token else '<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="%s"></script>' % esc(json.dumps({'token': token}))
        document = '''<!doctype html>
<html lang="%(lang)s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title><meta name="description" content="%(description)s">%(robots)s%(canonical)s%(alternates)s
<meta property="og:type" content="%(ogtype)s"><meta property="og:locale" content="%(locale)s"><meta property="og:site_name" content="%(name)s">
<meta property="og:title" content="%(title)s"><meta property="og:description" content="%(description)s"><meta property="og:url" content="%(url)s">
<meta name="theme-color" content="#F5B800"><link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="%(name)s RSS" href="%(feed)s">
<link rel="stylesheet" href="/assets/css/site.css"><script src="/assets/js/site.js" defer></script>%(schema)s</head>
<body><a class="skip-link" href="#main">%(skip)s</a>%(banner)s
<header class="site-header"><div class="container header-inner">%(brand)s<nav aria-label="%(main_nav)s">%(links)s</nav></div></header>
<main id="main" tabindex="-1">%(body)s</main>
<footer class="site-footer"><div class="container footer-inner"><div>%(brand)s<p>%(tagline)s</p></div><nav aria-label="%(footer_nav)s"><a href="%(feed)s">RSS</a>%(youtube)s<a href="%(homepage)s">noleunja.com ↗</a></nav><p class="footer-note">Software Quality Engineering<br>%(footer_note)s</p></div></footer>
%(analytics)s</body></html>''' % {
            'title': esc(title), 'description': esc(description), 'robots': robots, 'canonical': canonical, 'alternates': alternates,
            'schema': structured, 'brand': brand(t), 'links': ''.join(links), 'body': body, 'banner': banner,
            'url': esc(self.canonical(path)), 'ogtype': 'article' if schema and any(node.get('@type') == 'BlogPosting' for node in schema.get('@graph', [])) else 'website',
            'homepage': esc(self.settings['homepage']), 'analytics': analytics, 'youtube': '<a href="%s">YouTube</a>' % esc(self.settings['youtube']) if self.settings.get('youtube') else '', 'lang': t['html'], 'locale': t['locale'], 'name': esc(t['name']),
            'feed': self.p('/feed.xml'), 'skip': esc(t['skip']), 'main_nav': esc(t['main_nav']), 'footer_nav': esc(t['footer_nav']),
            'tagline': esc(t['tagline']), 'footer_note': esc(t['footer_note']),
        }
        target = self.output / (path.lstrip('/') + 'index.html' if path.endswith('/') else path.lstrip('/'))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(document, encoding='utf-8')
        if indexing and path != '/404.html':
            self.pages.append(path)

    def row(self, article):
        topic = self.settings['topics'][article['category']]['name']
        stamp = article['_published']
        date_html = '<time datetime="%s">%s</time>' % (esc(article['publishedAt']), stamp.strftime('%Y.%m.%d')) if stamp and article['status'] == 'published' and stamp <= datetime.now(timezone.utc) else '<span class="draft-label">%s</span>' % esc(self.t['draft'])
        return '<article class="article-row"><div class="row-topic">%s</div><div class="row-copy"><h3><a href="%s">%s</a></h3><p>%s</p></div><div class="row-date">%s</div></article>' % (esc(topic), esc(self.p('/articles/%s/' % article['slug'])), esc(article['title']), esc(article['description']), date_html)

    def topics(self, cards=False):
        populated = {a['category'] for a in self.articles}
        result = []
        for key, topic in self.settings['topics'].items():
            if cards:
                title = self.link(self.p('/topics/%s/' % key), topic['name']) if key in populated else esc(topic['name'])
                status = '<span class="topic-status">%s</span>' % esc(self.t['count'] % sum(a['category'] == key for a in self.articles) if key in populated else self.t['soon'])
                result.append('<article class="topic-card"><span class="topic-symbol" aria-hidden="true"></span><h3>%s</h3><p>%s</p>%s</article>' % (title, esc(topic['description']), status))
            else:
                result.append(self.link(self.p('/topics/%s/' % key), topic['name']) if key in populated else '<span>%s</span>' % esc(topic['name']))
        return ''.join(result)

    def home(self):
        t = self.t
        cta = self.p('/articles/') if self.articles else self.p('/#topics')
        hero = '<section class="container hero"><div class="hero-copy"><p class="discipline">Software Quality Engineering</p>%s<a class="button" href="%s">%s</a></div>%s</section>' % (t['hero'], cta, esc(t['cta'] if self.articles else t['cta_empty']), t['figure'])
        topic_strip = '<div class="topic-strip"><div class="container topic-strip-inner"><span class="strip-label">%s</span>%s</div></div>' % (esc(t['explore']), self.topics())
        principles = '<aside class="principles"><span class="small-yolk" aria-hidden="true"></span>%s</aside>' % t['principles']
        featured = next((a for a in self.articles if a['slug'] == self.settings.get('featured')), None)
        if featured:
            url = esc(self.p('/articles/%s/' % featured['slug']))
            left = '<div class="featured"><p class="section-label">%s</p><span class="topic-label">%s</span><h2><a href="%s">%s</a></h2><p>%s</p><a class="text-link" href="%s">%s</a></div>' % (esc(t['featured']), esc(self.settings['topics'][featured['category']]['name']), url, esc(featured['title']), esc(featured['description']), url, esc(t['read']))
        else:
            left = '<div class="launch-note" id="first-article">%s</div>' % (t['launch'] % self.p('/about/'))
        editorial = '<section class="container editorial-grid">%s%s</section>' % (left, principles)
        latest = ''
        if self.articles:
            latest = '<section class="container article-section"><div class="section-heading"><h2>%s</h2><a class="text-link" href="%s">%s</a></div>%s</section>' % (esc(t['latest']), self.p('/articles/'), esc(t['all']), ''.join(self.row(a) for a in self.articles[:6]))
        topic_grid = '<section class="topics-section" id="topics"><div class="container"><div class="section-heading"><div><p class="section-label">%s</p><h2>%s</h2></div></div><div class="topic-grid">%s</div></div></section>' % (esc(t['grid_label']), esc(t['grid_title']), self.topics(cards=True))
        home = self.base + self.p('/')
        schema = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'WebSite', '@id': home + '#website', 'name': t['name'], 'alternateName': '노른자랩' if self.prefix else 'NOLEUNJA LAB', 'url': home, 'inLanguage': t['inLanguage']},
            {'@type': 'Organization', '@id': self.base + '/#organization', 'name': '노른자랩', 'alternateName': 'NOLEUNJA LAB', 'url': self.settings['homepage'], 'sameAs': [self.settings[k] for k in ('youtube',) if self.settings.get(k)]},
        ]}
        self.layout(self.p('/'), t['home_title'], self.settings['description'], hero + topic_strip + editorial + latest + topic_grid, schema=schema, noindex=not self.articles)

    def listing(self, path, title, description, articles, intro='', nav='articles'):
        t = self.t
        pages = (len(articles) + PAGE_SIZE - 1) // PAGE_SIZE
        for n in range(1, pages + 1):
            url = path if n == 1 else path + 'page/%d/' % n
            heading = title if n == 1 else t['page_n'] % (title, n)
            items = articles[(n-1)*PAGE_SIZE:n*PAGE_SIZE]
            pagination = ''
            if pages > 1:
                links = []
                if n > 1:
                    links.append(self.link(path if n == 2 else path + 'page/%d/' % (n-1), t['prev']))
                links.append('<span aria-current="page">%s</span>' % (t['page_of'] % (n, pages)))
                if n < pages:
                    links.append(self.link(path + 'page/%d/' % (n+1), t['next']))
                pagination = '<nav class="pagination" aria-label="%s">%s</nav>' % (esc(t['pages_nav']), ''.join(links))
            lead = intro if n == 1 else '<p><a href="%s">%s</a></p>' % (esc(path), esc(t['back_first'] % title))
            body = '<div class="container page-heading"><p class="section-label">%s</p><h1>%s</h1><p>%s</p></div><section class="container listing"><div class="hub-intro">%s</div><p class="list-count">%s</p>%s%s</section>' % (esc(t['topic_records'] if nav == 'topics' else t['records']), esc(heading), esc(description), lead, esc(t['total'] % len(articles)), ''.join(self.row(a) for a in items), pagination)
            self.layout(url, heading + t['suffix'], description, body, nav=nav)

    def article(self, a):
        t = self.t
        path = self.p('/articles/%s/' % a['slug'])
        topic = self.settings['topics'][a['category']]
        author = self.settings['authors'].get(a.get('author'))
        author_url = self.p('/authors/%s/' % a.get('author'))
        draft = a['status'] != 'published' or not a['_published'] or a['_published'] > datetime.now(timezone.utc)
        breadcrumbs = '<nav class="breadcrumbs" aria-label="%s"><a href="%s">%s</a><span aria-hidden="true">/</span><a href="%s">%s</a><span aria-current="page">%s</span></nav>' % (esc(t['here']), self.p('/'), esc(t['home']), esc(self.p('/topics/%s/' % a['category'])), esc(topic['name']), esc(t['current']))
        heading = '<header class="article-heading">%s%s<h1 id="article-title">%s</h1><p class="article-deck">%s</p><div class="article-meta">' % (breadcrumbs, '<p class="draft-label">%s</p>' % esc(t['draft_full']) if draft else '', esc(a['title']), esc(a['description']))
        platforms = [PLATFORMS_EN[p] for p in a['platforms']] if self.prefix else a['platforms']
        heading += '<span>%s</span>' % esc(' · '.join(platforms))
        heading += '<span>%s</span>' % (t['by'] % self.link(author_url, author['name']) if author else esc(t['no_author']))
        if not draft:
            heading += '<span>%s <time datetime="%s">%s</time></span>' % (esc(t['published']), esc(a['publishedAt']), a['_published'].strftime('%Y.%m.%d'))
        if a.get('modifiedAt'):
            heading += '<span>%s <time datetime="%s">%s</time></span>' % (esc(t['modified']), esc(a['modifiedAt']), timestamp(a['modifiedAt']).strftime('%Y.%m.%d'))
        heading += '</div></header>'
        toc = '<aside class="toc"><nav aria-label="%s"><h2>%s</h2><a href="#answer-title">%s</a>%s<a href="#references">%s</a></nav></aside>' % (esc(t['toc_nav']), esc(t['toc']), esc(t['answer']), ''.join('<a href="#%s" class="toc-%s">%s</a>' % (esc(identifier), level, esc(label)) for level, identifier, label in a['_headings']), esc(t['refs']))
        answer = '<section class="answer-box" aria-labelledby="answer-title"><h2 id="answer-title">%s</h2><p>%s</p><dl><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl></section>' % (esc(t['answer']), esc(a['summary']), esc(t['audience']), esc(a['audience']), esc(t['scope']), esc(a['scope']))
        sources = '<section class="references" aria-labelledby="references"><h2 id="references">%s</h2><ol>%s</ol></section>' % (esc(t['refs']), ''.join('<li><a href="%s">%s</a><p>%s</p><small>%s</small></li>' % (esc(s['url']), esc(s['title']), esc(s['supports']), esc(t['checked'] % s['accessedAt'])) for s in a['sources']))
        note = ''
        if a.get('changeLog'):
            note += '<section class="change-log"><h2>%s</h2><ul>%s</ul></section>' % (esc(t['changes']), ''.join('<li>%s — %s</li>' % (esc(c['date']), esc(c['summary'])) for c in a['changeLog']))
        if author:
            note += '<div class="author-note" id="author-note"><span class="small-yolk" aria-hidden="true"></span><div><strong>%s</strong><p>%s</p></div></div>' % (self.link(author_url, author['name']), esc(author['description']))
        by_slug = {item['slug']: item for item in self.articles}
        related = [by_slug[s] for s in a.get('relatedArticles', []) if s in by_slug]
        related_html = '<aside class="related" id="related" aria-label="%s"><h2>%s</h2>%s</aside>' % (esc(t['related_label']), esc(t['related']), ''.join(self.row(item) for item in related)) if related else ''
        body = '<div class="container article-container">%s<article aria-labelledby="article-title"><div class="article-summary prose">%s</div><div class="reading-layout">%s<div class="reading-content"><div class="prose">%s%s%s</div>%s</div></div></article></div>' % (heading, answer, toc, a['_body'], sources, note, related_html)
        schema = None
        if not draft:
            posting = {'@type': 'BlogPosting', 'headline': a['title'], 'description': a['description'], 'mainEntityOfPage': self.canonical(path), 'inLanguage': t['inLanguage'], 'datePublished': a['publishedAt'],
                      'author': {'@type': author['type'], 'name': author['name'], 'url': self.canonical(author_url)},
                      'publisher': {'@type': 'Organization', 'name': '노른자랩', 'alternateName': 'NOLEUNJA LAB', 'url': self.settings['homepage']}}
            if a.get('modifiedAt'):
                posting['dateModified'] = a['modifiedAt']
            schema = {'@context': 'https://schema.org', '@graph': [posting, {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i, 'name': label, 'item': self.canonical(url)}
                for i, (label, url) in enumerate([(t['home'], self.p('/')), (topic['name'], self.p('/topics/%s/' % a['category'])), (a['title'], path)], 1)]}]}
        self.layout(path, a['title'] + t['suffix'], a['description'], body, nav='articles', schema=schema, noindex=draft)

    def information(self):
        t = self.t
        self.layout(self.p('/about/'), t['about_title'], t['about_desc'], '<div class="container information prose">%s</div>' % (t['about_body'] % esc(self.settings['homepage'])), nav='about')
        if not self.prefix:
            # One 404 page serves every path, so it speaks both languages.
            self.layout('/404.html', '페이지를 찾을 수 없습니다 · Page not found — 노른자랩', '주소를 확인하거나 노른자랩 홈에서 글을 찾아보세요.', '<div class="container error-page"><span class="error-number">404</span><h1>이 페이지는<br>찾을 수 없습니다.</h1><p>주소가 바뀌었거나 아직 공개되지 않은 페이지입니다.</p><p lang="en">This page could not be found. It may have moved or is not published yet.</p><a class="button" href="/">노른자랩 홈으로</a> <a class="text-link" href="/en/" lang="en">English home</a></div>', noindex=True)

    def render(self):
        t = self.t
        self.home()
        self.information()
        if self.articles:
            self.listing(self.p('/articles/'), t['list_title'], t['list_desc'], self.articles)
            self.layout(self.p('/topics/'), t['topics_title'], t['topics_desc'], '<div class="container page-heading">%s</div><div class="container topic-grid topics-index">%s</div>' % (t['topics_head'], self.topics(cards=True)), nav='topics')
        for key, topic in self.settings['topics'].items():
            articles = [a for a in self.articles if a['category'] == key]
            if articles:
                intro = '<h2>%s</h2><p>%s</p>' % (esc(t['covers']), esc(topic['details']))
                self.listing(self.p('/topics/%s/' % key), topic['name'], topic['description'], articles, intro=intro, nav='topics')
        for key, author in self.settings['authors'].items():
            articles = [a for a in self.articles if a.get('author') == key]
            if articles:
                self.listing(self.p('/authors/%s/' % key), author['name'], author['description'], articles,
                             intro='<p>%s</p>' % esc(t['author_intro'] % (t['org_author'] if author['type'] == 'Organization' else t['person_author'])))
        for a in self.articles:
            self.article(a)
            for name in a.get('assets', []):
                target = self.output / 'assets' / 'articles' / a['slug'] / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(a['_source'] / 'assets' / name, target)
        self.feed()

    def feed(self):
        t = self.t
        rss = ET.Element('rss', version='2.0')
        channel = ET.SubElement(rss, 'channel')
        for key, value in [('title', t['name']), ('link', self.base + self.p('/')), ('description', self.settings['description']), ('language', t['inLanguage'])]:
            ET.SubElement(channel, key).text = value
        if not self.preview:
            for a in self.articles[:20]:
                item = ET.SubElement(channel, 'item')
                url = self.canonical(self.p('/articles/%s/' % a['slug']))
                for key, value in [('title', a['title']), ('link', url), ('description', a['description']), ('pubDate', format_datetime(a['_published']))]:
                    ET.SubElement(item, key).text = value
                ET.SubElement(item, 'guid', isPermaLink='true').text = url
        target = self.output / self.p('/feed.xml').lstrip('/')
        target.parent.mkdir(parents=True, exist_ok=True)
        ET.ElementTree(rss).write(target, encoding='utf-8', xml_declaration=True)


def write_index(output, sites, preview):
    """Sitemap and robots cover both languages; Cloudflare Pages runs the language middleware on / only."""
    ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('', ns)
    sitemap = ET.Element('{%s}urlset' % ns)
    for site in sites:
        by_path = {site.p('/articles/%s/' % a['slug']): a for a in site.articles}
        for path in sorted(site.pages):
            node = ET.SubElement(sitemap, '{%s}url' % ns)
            ET.SubElement(node, '{%s}loc' % ns).text = site.canonical(path)
            if path in by_path:
                a = by_path[path]
                ET.SubElement(node, '{%s}lastmod' % ns).text = a.get('modifiedAt') or a['publishedAt']
    ET.ElementTree(sitemap).write(output / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    base = sites[0].base
    robots = 'User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % base
    (output / 'robots.txt').write_text('User-agent: *\nDisallow: /\n' if preview else robots, encoding='utf-8')
    if not preview:
        (output / '_routes.json').write_text('{"version": 1, "include": ["/"], "exclude": []}\n', encoding='utf-8')
        (output / '_headers').write_text(HEADERS, encoding='utf-8')


HEADERS = '''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY

https://:project.pages.dev/*
  X-Robots-Tag: noindex

https://:version.:project.pages.dev/*
  X-Robots-Tag: noindex
'''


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
    en_settings = english_settings(source, settings)
    en_articles = load_translations(source, articles)
    if output.exists():
        require((output / '.build-output').is_file(), '빌드 산출물 표시가 없는 디렉터리는 덮어쓰지 않습니다: ' + str(output))
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix='.%s-build-' % output.name, dir=output.parent))
    backup = staging.with_name(staging.name + '-previous')
    try:
        copy_shared_assets(staging)
        sites = [Site(staging, settings, articles, preview), Site(staging, en_settings, en_articles, preview, 'en')]
        sites[0].other, sites[1].other = sites[1], sites[0]
        for site in sites:
            site.render()
        write_index(staging, sites, preview)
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
        return {'articles': len(articles), 'translations': len(en_articles), 'pages': count, 'preview': preview}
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
    print('%s: 글 %d개(영문 %d개), HTML %d개 — %s' % ('미리보기' if args.preview else '운영 빌드', result['articles'], result['translations'], result['pages'], 'preview/' if args.preview else 'site/'))


if __name__ == '__main__':
    main()
