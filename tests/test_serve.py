import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from scripts.serve import create_server


class ServeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'index.html').write_text('<h1>노른자랩</h1>')
        (self.root / '404.html').write_text('<h1>찾을 수 없습니다</h1>')
        (self.root / '.build-output').write_text('internal')
        (self.root / 'empty').mkdir()
        self.server = create_server(self.root, 0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = 'http://127.0.0.1:%d' % self.server.server_port

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.tmp.cleanup()

    def test_real_page_returns_200(self):
        with urlopen(self.url + '/') as response:
            self.assertEqual(200, response.status)
            self.assertIn('노른자랩', response.read().decode())

    def test_local_preview_never_reuses_stale_builds(self):
        with urlopen(self.url + '/') as response:
            self.assertEqual('no-store', response.headers.get('Cache-Control'))

    def test_missing_page_has_custom_body_and_real_404(self):
        with self.assertRaises(HTTPError) as caught:
            urlopen(self.url + '/missing/')
        self.assertEqual(404, caught.exception.code)
        self.assertIn('찾을 수 없습니다', caught.exception.read().decode())
        with self.assertRaises(HTTPError) as head:
            urlopen(Request(self.url + '/missing/', method='HEAD'))
        self.assertEqual(b'', head.exception.read())

    def test_hidden_files_and_directory_listings_are_not_exposed(self):
        for path in ['/.build-output', '/%2ebuild-output', '/empty/']:
            with self.subTest(path=path), self.assertRaises(HTTPError) as caught:
                urlopen(self.url + path)
            self.assertEqual(404, caught.exception.code)


if __name__ == '__main__':
    unittest.main()
