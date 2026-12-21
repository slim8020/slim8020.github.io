"""Serve generated files on localhost with the real custom 404 response."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class StaticHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def send_head(self):
        parts = unquote(urlsplit(self.path).path).split('/')
        if any(part.startswith('.') for part in parts if part):
            self.send_error(404)
            return None
        return super().send_head()

    def list_directory(self, path):
        self.send_error(404)
        return None

    def send_error(self, code, message=None, explain=None):
        custom = Path(self.directory) / '404.html'
        if code != 404 or not custom.is_file():
            return super().send_error(code, message, explain)
        body = custom.read_bytes()
        self.send_response(404)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)


def create_server(directory, port=4174):
    directory = Path(directory).resolve()
    if not (directory / 'index.html').is_file():
        raise ValueError('먼저 scripts/build.py로 사이트를 생성하세요.')
    return ThreadingHTTPServer(('127.0.0.1', port), partial(StaticHandler, directory=str(directory)))


def main():
    parser = argparse.ArgumentParser(description='노른자랩 로컬 정적 서버')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--preview', action='store_true', help='초안을 포함한 preview/ 실행')
    mode.add_argument('--homepage', action='store_true', help='공식 홈페이지 homepage-site/ 실행')
    parser.add_argument('--port', type=int, default=4174)
    args = parser.parse_args()
    try:
        directory = 'homepage-site' if args.homepage else ('preview' if args.preview else 'site')
        server = create_server(ROOT / directory, args.port)
    except (ValueError, OSError) as error:
        parser.exit(1, '실행 실패: %s\n' % error)
    print('노른자랩 %s: http://127.0.0.1:%d' % (directory, server.server_port), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
