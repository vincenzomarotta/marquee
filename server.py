#!/usr/bin/env python3
"""Serves Marquee to your network and relays remote-control commands between its browsers.

    python3 server.py [port] [address]      (defaults: 5174, all addresses)

Screens (a TV, a computer) keep an event stream open and report what they're playing;
phones send commands through /remote/cmd. Standard library only.
Anyone on your network can use the remote, the same as anyone could open the page.
"""
import json
import queue
import sys
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

players = {}  # id -> {"name", "state", "seen", "live", "q"}
lock = threading.Lock()


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def end_headers(self):
        if not self.path.startswith('/remote/'):
            self.send_header('Cache-Control', 'no-cache')  # a nightly update shows up on the next load
        super().end_headers()

    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path, _, qs = self.path.partition('?')
        if any(part.startswith('.') for part in path.split('/')):  # .git and other hidden files stay private
            return self.send_error(404)
        if path == '/remote/players':
            now = time.time()
            with lock:
                for k in [k for k, p in players.items() if not p['live'] and now - p['seen'] > 60]:
                    del players[k]
                return self.send_json([{'id': k, 'name': p['name'], 'state': p['state']} for k, p in players.items() if p['live']])
        if path == '/remote/events':
            return self.events(parse_qs(qs))
        super().do_GET()

    def do_HEAD(self):
        path = self.path.partition('?')[0]
        if any(part.startswith('.') for part in path.split('/')):
            return self.send_error(404)
        super().do_HEAD()

    # one open stream per screen; commands for it arrive here
    def events(self, q):
        pid, name = q.get('id', [''])[0][:64], q.get('name', ['Marquee'])[0][:60]
        if not pid:
            return self.send_json({'error': 'id missing'}, 400)
        box = queue.Queue()
        with lock:
            players[pid] = {'name': name, 'state': players.get(pid, {}).get('state'), 'seen': time.time(), 'live': True, 'q': box}
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        try:
            while True:
                try:
                    self.wfile.write(f'data: {json.dumps(box.get(timeout=15))}\n\n'.encode())
                except queue.Empty:
                    self.wfile.write(b': ping\n\n')  # also how a closed tab gets noticed
                self.wfile.flush()
        except OSError:
            pass
        finally:
            with lock:
                if players.get(pid, {}).get('q') is box:
                    players[pid].update(live=False, seen=time.time())

    def do_POST(self):
        path = self.path.partition('?')[0]
        try:
            n = int(self.headers.get('Content-Length') or 0)
            body = json.loads(self.rfile.read(min(n, 65536)) or b'{}')
        except ValueError:
            return self.send_json({'error': 'bad JSON'}, 400)
        with lock:
            p = players.get(str(body.get('id')))
            if path == '/remote/state' and p:
                p['state'], p['seen'] = body.get('state'), time.time()
                return self.send_json({})
            if path == '/remote/cmd' and p and p['live']:
                p['q'].put({'cmd': body.get('cmd'), 'arg': body.get('arg')})
                return self.send_json({})
        self.send_json({'error': 'no such screen'}, 404)


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5174
    host = sys.argv[2] if len(sys.argv) > 2 else ''
    server = ThreadingHTTPServer((host, port), partial(Handler, directory=str(Path(__file__).resolve().parent)))
    server.daemon_threads = True
    print(f'Marquee on http://{host or "0.0.0.0"}:{port}', flush=True)
    server.serve_forever()
