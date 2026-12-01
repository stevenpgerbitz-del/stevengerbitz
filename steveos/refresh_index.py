#!/usr/bin/env python3
"""Build the public list of .txt content; optionally run a local preview server."""
from pathlib import Path
import json, argparse, os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / 'content'
def refresh():
    files = sorted(p.relative_to(CONTENT).as_posix() for p in CONTENT.rglob('*.txt') if p.is_file() and not p.is_symlink())
    (CONTENT / 'index.json').write_text(json.dumps({'files':files}, indent=2)+'\n', encoding='utf-8')
    return len(files)
if __name__ == '__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--serve',action='store_true'); parser.add_argument('--port',type=int,default=8000); args=parser.parse_args()
    print(f'Indexed {refresh()} text files.')
    if args.serve:
        os.chdir(ROOT)
        class Handler(SimpleHTTPRequestHandler):
            def do_GET(self):
                if self.path.split('?')[0]=='/content/index.json': refresh()
                super().do_GET()
        print(f'Open http://localhost:{args.port}/ (Ctrl+C to stop).',flush=True)
        ThreadingHTTPServer(('127.0.0.1',args.port),Handler).serve_forever()
