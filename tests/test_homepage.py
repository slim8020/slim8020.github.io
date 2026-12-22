import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.build import BuildError, check_links
from scripts.build_homepage import build_homepage


class HomepageTests(unittest.TestCase):
    def test_build_publishes_only_homepage_files_and_search_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'public'
            build_homepage(output)
            self.assertEqual(check_links(output), 3)
            self.assertEqual({p.relative_to(output).as_posix() for p in output.rglob('*') if p.is_file()}, {
                'index.html', 'en/index.html', '404.html', 'styles.css', 'favicon.svg',
                'robots.txt', 'sitemap.xml', '_headers', '_routes.json',
            })
            page = (output / 'index.html').read_text()
            self.assertIn('<link rel="canonical" href="https://noleunja.com/">', page)
            self.assertNotIn('noindex', page)
            self.assertIn('개발 중', page)
            self.assertIn('https://blog.noleunja.com/', page)
            self.assertNotIn('github.com/slim8020/QREL', page)
            data = page.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0]
            graph = json.loads(data)['@graph']
            self.assertEqual({item['@type'] for item in graph}, {'Organization', 'WebSite', 'SoftwareApplication'})
            self.assertTrue(all('offers' not in item and 'aggregateRating' not in item for item in graph))
            urls = ET.parse(output / 'sitemap.xml').findall('.//{*}loc')
            self.assertEqual([u.text for u in urls], ['https://noleunja.com/', 'https://noleunja.com/en/'])
            english = (output / 'en/index.html').read_text()
            self.assertIn('<html lang="en">', english)
            self.assertIn('<link rel="canonical" href="https://noleunja.com/en/">', english)
            for html_page in (page, english):
                self.assertIn('hreflang="x-default" href="https://noleunja.com/"', html_page)
            self.assertIn('href="/?lang=en"', page)
            self.assertIn('href="/?lang=ko"', english)
            for html_page in (page, english):
                self.assertIn('href="mailto:noleunja.lab@gmail.com"', html_page)
                self.assertIn('href="https://www.youtube.com/@noleunja-lab"', html_page)
            self.assertIn('noindex', (output / '404.html').read_text())
            headers = (output / '_headers').read_text()
            self.assertIn('https://:project.pages.dev/*', headers)
            self.assertIn('X-Robots-Tag: noindex', headers)
            build_homepage(output)

    def test_build_refuses_unrelated_directory_and_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            output = root / 'keep'
            output.mkdir()
            sentinel = output / 'important.txt'
            sentinel.write_text('keep')
            with self.assertRaises(BuildError):
                build_homepage(output)
            self.assertEqual(sentinel.read_text(), 'keep')
            link = root / 'link'
            link.symlink_to(output, target_is_directory=True)
            with self.assertRaises(BuildError):
                build_homepage(link)
            with self.assertRaises(BuildError):
                build_homepage(root / 'output-link', source=link)

    def test_broken_input_preserves_previous_output(self):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / 'source'
            shutil.copytree(Path(__file__).parents[1] / 'homepage', source)
            output = root / 'public'
            build_homepage(output, source)
            original = (output / 'index.html').read_bytes()
            (source / 'index.html').write_text(
                '<meta name="generator" content="NOLEUNJA LAB homepage">'
                '<h1>Broken</h1><a href="/missing/">Missing</a>')
            with self.assertRaises(BuildError):
                build_homepage(output, source)
            self.assertEqual((output / 'index.html').read_bytes(), original)
