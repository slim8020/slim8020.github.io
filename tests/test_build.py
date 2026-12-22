import json
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from scripts.build import BuildError, build, check_links


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.source = self.root / 'content'
        self.source.mkdir()
        settings = json.loads((Path(__file__).parents[1] / 'content/site.json').read_text())
        (self.source / 'site.json').write_text(json.dumps(settings))
        (self.source / 'en').mkdir()
        shutil.copyfile(Path(__file__).parents[1] / 'content/en/site.json', self.source / 'en/site.json')
        self.output = self.root / 'output'

    def tearDown(self):
        self.tmp.cleanup()

    def article(self, slug='a-post', status='published', **changes):
        data = {
            'slug': slug, 'status': status, 'title': 'API 테스트의 판단 기준',
            'description': '입력과 응답을 기준으로 API의 동작을 확인하는 방법입니다.',
            'category': 'automation-api', 'topics': ['API'], 'platforms': ['플랫폼 공통'],
            'articleType': 'concept', 'audience': 'QA 엔지니어',
            'question': 'API 테스트에서 무엇을 확인해야 할까?',
            'summary': '입력 조건과 기대 결과를 함께 정의합니다.',
            'scope': '기능 검증. 성능 측정은 다루지 않습니다.',
            'author': 'noleunja-lab',
            'reviewer': {'name': '테스트 검토자', 'mode': 'self', 'scope': '문장과 근거 확인'},
            'reviewedAt': '2025-01-01T09:00:00+09:00',
            'publishedAt': '2025-01-02T09:00:00+09:00',
            'sources': [{'title': 'HTTP 개요', 'url': 'https://developer.mozilla.org/en-US/docs/Web/HTTP',
                         'accessedAt': '2025-01-01', 'supports': '요청과 응답의 개념'}],
            'aiAssistance': {'used': True, 'tasks': '구조 정리', 'humanReview': '근거와 예시 확인'},
            'assets': [], 'relatedArticles': [],
        }
        data.update(changes)
        directory = self.source / 'articles' / slug
        directory.mkdir(parents=True)
        (directory / 'meta.json').write_text(json.dumps(data, ensure_ascii=False))
        (directory / 'body.html').write_text(
            '<section id="problem"><h2 id="problem-title">문제와 조건</h2>'
            '<p>입력과 기대 결과를 정합니다.</p></section>'
            '<section id="limits"><h2 id="limits-title">적용 한계</h2>'
            '<p>이 설명은 기능 검증에 한정합니다.</p></section>')
        return directory, data

    def translation(self, slug='a-post', body=None):
        directory = self.source / 'en/articles' / slug
        directory.mkdir(parents=True)
        (directory / 'meta.json').write_text(json.dumps({
            'slug': slug, 'title': 'How to judge an API test', 'description': 'Checking API behavior by input and response.',
            'audience': 'QA engineers', 'question': 'What should an API test check?', 'summary': 'Define inputs with expected results.',
            'scope': 'Functional verification only.', 'topics': ['API'],
            'sources': [{'title': 'An overview of HTTP', 'supports': 'Requests and responses'}]}))
        (directory / 'body.html').write_text(body or (
            '<section id="problem"><h2 id="problem-title">Problem and conditions</h2>'
            '<p>Define inputs and expected results.</p></section>'
            '<section id="limits"><h2 id="limits-title">Limits</h2>'
            '<p>This covers functional verification only.</p></section>'))

    def test_english_translation_is_published_with_hreflang_and_switch(self):
        self.article()
        self.translation()
        build(self.source, self.output)
        page = (self.output / 'en/articles/a-post/index.html').read_text()
        self.assertIn('<html lang="en">', page)
        self.assertIn('How to judge an API test', page)
        self.assertIn('All platforms', page)
        self.assertIn('<link rel="canonical" href="https://blog.noleunja.com/en/articles/a-post/">', page)
        self.assertIn('hreflang="x-default" href="https://blog.noleunja.com/articles/a-post/"', page)
        self.assertIn('href="/articles/a-post/" hreflang="ko"', page)
        korean = (self.output / 'articles/a-post/index.html').read_text()
        self.assertIn('href="/en/articles/a-post/" hreflang="en"', korean)
        self.assertIn('href="/?lang=en"', (self.output / 'index.html').read_text())
        self.assertIn('naver-site-verification', (self.output / 'index.html').read_text())
        self.assertIn('href="https://www.youtube.com/@noleunja-lab"', (self.output / 'en/index.html').read_text())
        self.assertNotIn('naver-site-verification', (self.output / 'en/index.html').read_text())
        self.assertIn('href="/?lang=ko"', (self.output / 'en/index.html').read_text())
        locations = {node.text for node in ET.parse(self.output / 'sitemap.xml').getroot().findall('{*}url/{*}loc')}
        self.assertIn('https://blog.noleunja.com/en/articles/a-post/', locations)
        self.assertTrue((self.output / 'en/feed.xml').is_file())
        about = (self.output / 'en/about/index.html').read_text()
        self.assertIn('>About</a>', about)
        self.assertIn('<h1>Thinking about quality', about)
        self.assertIn('"include": ["/"]', (self.output / '_routes.json').read_text())

    def test_untranslated_article_has_no_english_twin(self):
        self.article()
        build(self.source, self.output)
        self.assertFalse((self.output / 'en/articles/a-post').exists())
        korean = (self.output / 'articles/a-post/index.html').read_text()
        self.assertNotIn('hreflang="en" href=', korean)
        self.assertIn('href="/?lang=en"', korean)

    def test_translation_must_keep_original_structure(self):
        self.article()
        self.translation(body='<section id="problem"><h2 id="problem-title">Problem</h2><p>Merged.</p></section>')
        with self.assertRaises(BuildError):
            build(self.source, self.output)

    def test_empty_site_is_noindex_without_fake_navigation(self):
        build(self.source, self.output)
        home = (self.output / 'index.html').read_text()
        self.assertIn('noindex', home)
        self.assertIn('첫 아티클', home)
        self.assertNotIn('href="/articles/"', home)
        self.assertIn('static.cloudflareinsights.com/beacon.min.js', home)
        self.assertFalse((self.output / 'topics').exists())
        self.assertFalse((self.output / 'authors').exists())
        locations = {node.text for node in ET.parse(self.output / 'sitemap.xml').getroot().findall('{*}url/{*}loc')}
        self.assertEqual(locations, {'https://blog.noleunja.com/about/', 'https://blog.noleunja.com/en/about/'})
        check_links(self.output)

    def test_drafts_reviewed_and_future_posts_are_not_published(self):
        self.article('draft-post', 'draft')
        self.article('reviewed-post', 'reviewed')
        self.article('future-post', publishedAt='2099-01-01T00:00:00+09:00')
        build(self.source, self.output)
        self.assertFalse((self.output / 'articles').exists())
        for path in [self.output / 'feed.xml', self.output / 'sitemap.xml']:
            self.assertNotIn('draft-post', path.read_text())
            self.assertNotIn('future-post', path.read_text())

    def test_published_page_has_static_content_metadata_and_author(self):
        self.article()
        build(self.source, self.output)
        page = (self.output / 'articles/a-post/index.html').read_text()
        self.assertIn('입력과 기대 결과를 정합니다.', page)
        self.assertIn('href="#problem-title"', page)
        self.assertIn('https://blog.noleunja.com/articles/a-post/', page)
        self.assertIn('BlogPosting', page)
        self.assertIn('BreadcrumbList', page)
        import re
        schema = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S).group(1))
        self.assertEqual({'BlogPosting', 'BreadcrumbList'}, {item['@type'] for item in schema['@graph']})
        self.assertIn('property="og:type" content="article"', page)
        self.assertNotIn('noindex', page)
        self.assertTrue((self.output / 'authors/noleunja-lab/index.html').exists())
        self.assertTrue((self.output / 'topics/automation-api/index.html').exists())
        self.assertFalse((self.output / 'topics/qrel').exists())
        self.assertIn('a-post', (self.output / 'feed.xml').read_text())
        check_links(self.output)

    def test_pagination_boundary_and_canonical(self):
        for n in range(12):
            self.article('post-%02d' % n)
        build(self.source, self.output)
        self.assertFalse((self.output / 'articles/page').exists())
        self.article('post-12')
        build(self.source, self.output)
        page = (self.output / 'articles/page/2/index.html').read_text()
        self.assertIn('https://blog.noleunja.com/articles/page/2/', page)
        self.assertNotIn('href="/articles/page/3/"', page)
        first = (self.output / 'articles/index.html').read_text()
        self.assertLess(first.index('/articles/post-00/'), first.index('/articles/post-01/'))
        self.assertIn('/topics/automation-api/page/2/', (self.output / 'sitemap.xml').read_text())
        check_links(self.output)

    def test_preview_is_distinct_noindex_and_not_in_feeds(self):
        self.article('draft-post', 'draft', author=None, reviewer=None, reviewedAt=None, publishedAt=None)
        build(self.source, self.output, preview=True)
        page = (self.output / 'articles/draft-post/index.html').read_text()
        self.assertIn('검토용 초안', page)
        self.assertIn('noindex', page)
        self.assertNotIn('"@type": "BlogPosting"', page)
        self.assertNotIn('cloudflareinsights', page)
        self.assertNotIn('draft-post', (self.output / 'sitemap.xml').read_text())
        self.assertNotIn('draft-post', (self.output / 'feed.xml').read_text())
        check_links(self.output)

    def test_core_answer_precedes_toc_in_reading_order(self):
        self.article()
        build(self.source, self.output)
        page = (self.output / 'articles/a-post/index.html').read_text()
        self.assertLess(page.index('id="answer-title"'), page.index('aria-label="글 목차"'))
        self.assertEqual(1, page.count('id="answer-title"'))

    def test_published_requires_real_review_and_dates(self):
        directory, data = self.article(reviewer=None, reviewedAt=None)
        with self.assertRaises(BuildError):
            build(self.source, self.output)
        data['reviewer'] = {'name': '검토자', 'mode': 'self', 'scope': '확인'}
        data['reviewedAt'] = '2025-01-01'
        (directory / 'meta.json').write_text(json.dumps(data))
        with self.assertRaises(BuildError):
            build(self.source, self.output)

    def test_ai_reviewed_article_publishes_without_ai_note(self):
        self.article(
            reviewer={'name': 'Codex (AI)', 'mode': 'ai', 'scope': '원문과 개념 대조'},
            aiAssistance={'used': True, 'tasks': '초안 작성과 원문 대조', 'humanReview': None},
        )
        build(self.source, self.output)
        page = (self.output / 'articles/a-post/index.html').read_text()
        self.assertNotIn('작성·AI 활용 안내', page)
        self.assertNotIn('noindex', page)
        self.assertNotIn('noindex', (self.output / 'index.html').read_text())
        self.assertIn('https://blog.noleunja.com/', (self.output / 'sitemap.xml').read_text())
        check_links(self.output)

    def test_ai_only_review_rejects_human_review_claims(self):
        self.article(
            reviewer={'name': 'Codex (AI)', 'mode': 'ai', 'scope': '자료 대조'},
            aiAssistance={'used': True, 'tasks': 'AI 작성', 'humanReview': '사람 검토 완료'},
        )
        with self.assertRaises(BuildError):
            build(self.source, self.output)

    def test_human_review_modes_still_require_human_review_scope(self):
        self.article(aiAssistance={'used': True, 'tasks': '구조 정리', 'humanReview': None})
        with self.assertRaises(BuildError):
            build(self.source, self.output)

    def test_unsafe_html_and_urls_fail_without_destroying_last_build(self):
        directory, original = self.article()
        build(self.source, self.output)
        home = (self.output / 'index.html').read_bytes()
        bodies = [
            '<script>alert(1)</script>', '<img src="x" onerror="alert(1)">',
            '<a href="javascript:alert(1)">실행</a>',
            '<a href="//evil.example/a">외부</a>',
            '<h2 id="main">중복 ID</h2>', '<h1>두 번째 제목</h1>',
            '<p><strong>닫히지 않은 문장</p>',
        ]
        for body in bodies:
            with self.subTest(body=body):
                (directory / 'body.html').write_text(body)
                with self.assertRaises(BuildError):
                    build(self.source, self.output)
                self.assertEqual(home, (self.output / 'index.html').read_bytes())

    def test_metadata_is_escaped_and_json_ld_cannot_close_script(self):
        self.article(title='제목 </script><img src=x onerror=alert(1)> "인용"')
        build(self.source, self.output)
        page = (self.output / 'articles/a-post/index.html').read_text()
        self.assertNotIn('<img src=x', page)
        self.assertIn('&lt;/script&gt;', page)
        import re
        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
            json.loads(raw)

    def test_html_declarations_comments_and_processing_instructions_are_rejected(self):
        directory, _ = self.article()
        for prefix in [
            '<![CDATA[><script>alert(1)</script>]]>',
            '<!DOCTYPE html>', '<?xml version="1.0"?>',
            '<!--><script>alert(1)</script>-->', '<!-- internal note -->',
        ]:
            with self.subTest(prefix=prefix):
                (directory / 'body.html').write_text(prefix + '<h2 id="safe-heading">본문</h2><p>내용</p>')
                with self.assertRaises(BuildError):
                    build(self.source, self.output)

    def test_shared_asset_symlinks_and_unknown_files_are_rejected(self):
        repository = Path(__file__).parents[1]
        fake_root = self.root / 'fake-root'
        shutil.copytree(repository / 'assets', fake_root / 'assets')
        secret = self.root / 'secret.txt'
        secret.write_text('private material')
        leaked = fake_root / 'assets/private.txt'
        leaked.symlink_to(secret)
        with patch('scripts.build.ROOT', fake_root), self.assertRaises(BuildError):
            build(self.source, self.output)
        self.assertFalse(self.output.exists())
        leaked.unlink()
        leaked.write_text('unlisted file')
        with patch('scripts.build.ROOT', fake_root), self.assertRaises(BuildError):
            build(self.source, self.output)

    def test_article_root_cannot_point_outside_content(self):
        directory, _ = self.article()
        external = self.root / 'external-articles'
        directory.parent.rename(external)
        (self.source / 'articles').symlink_to(external, target_is_directory=True)
        with self.assertRaises(BuildError):
            build(self.source, self.output)
        self.assertFalse(self.output.exists())

    def test_invalid_source_and_path_are_rejected(self):
        directory, data = self.article()
        for changes in [
            {'slug': '../escape'}, {'category': 'unknown'},
            {'sources': [{'title': '가짜 출처', 'url': 'javascript:alert(1)',
                          'accessedAt': '2025-01-01', 'supports': '주장'}]},
            {'modifiedAt': '2024-01-01T00:00:00+09:00'},
            {'status': 'publsihed'},
        ]:
            with self.subTest(changes=changes):
                (directory / 'meta.json').write_text(json.dumps(dict(data, **changes)))
                with self.assertRaises(BuildError):
                    build(self.source, self.output)

    def test_asset_symlink_and_unlisted_asset_are_rejected(self):
        directory, data = self.article(assets=['photo.png'])
        assets = directory / 'assets'
        assets.mkdir()
        outside = self.root / 'private.png'
        outside.write_bytes(b'private')
        (assets / 'photo.png').symlink_to(outside)
        with self.assertRaises(BuildError):
            build(self.source, self.output)

    def test_stale_articles_are_removed_after_successful_build(self):
        directory, data = self.article()
        build(self.source, self.output)
        data['status'] = 'draft'
        (directory / 'meta.json').write_text(json.dumps(data))
        build(self.source, self.output)
        self.assertFalse((self.output / 'articles/a-post').exists())

    def test_rss_limit_and_fresh_dates(self):
        for n in range(21):
            self.article('post-%02d' % n, publishedAt='2025-01-%02dT09:00:00+09:00' % (n+2))
        build(self.source, self.output)
        feed = ET.parse(self.output / 'feed.xml').getroot()
        self.assertEqual(20, len(feed.findall('./channel/item')))
        self.assertTrue(feed.find('./channel/item/link').text.endswith('/post-20/'))
        self.assertNotIn('/post-00/', (self.output / 'feed.xml').read_text())


if __name__ == '__main__':
    unittest.main()
