"""Ouvre l'encyclopédie sur cet ordinateur : python serveur.py, puis http://localhost:8000
Les ajouts faits dans les formulaires vont dans ajouts/ajouts.json et ajouts/images/."""
import json, os, re, secrets, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

ICI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ICI, 'site')
AJOUTS = os.path.join(ICI, 'ajouts', 'ajouts.json')
IMAGES = os.path.join(ICI, 'ajouts', 'images')
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HOTES = {f'localhost:{PORT}', f'127.0.0.1:{PORT}'}
COLLECTIONS = ('calibres', 'montres', 'pieces')
verrou = threading.Lock()

# Remplace, en local, la base et l'envoi d'images que claude.ai fournit à la page.
PONT = r"""{
const U={calibres:{},montres:{},pieces:{}},ecoute={};
const parle=k=>(ecoute[k]||[]).forEach(f=>f({docs:Object.entries(U[k]).map(([id,d])=>({id,data:()=>d})),metadata:{fromCache:false}}));
const envoi=async(u,o)=>{const r=await fetch(u,o);if(!r.ok)throw new Error(u+' : '+r.status);return r.json()};
const lu=envoi('/_local/ajouts').then(d=>{for(const k in U)Object.assign(U[k],d[k])});
const ecrit=async(chemin,data)=>{await envoi('/_local/doc',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({chemin,data})});const i=chemin.indexOf('/'),k=chemin.slice(0,i),id=chemin.slice(i+1);if(data)U[k][id]=data;else delete U[k][id];parle(k)};
const db={collection:k=>({onSnapshot(f,e){(ecoute[k]??=[]).push(f);lu.then(()=>parle(k),e)}}),doc:p=>({set:d=>ecrit(p,d),delete:()=>ecrit(p,null)})};
const assets={upload:b=>envoi('/_local/image',{method:'POST',headers:{'Content-Type':b.type},body:b}),delete:id=>envoi('/_local/image/'+id,{method:'DELETE'})};
window.claude={use:async n=>({db,assets})[n]||null};
}"""
TYPES = {'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'image/gif': 'gif'}


def lire():
    try:
        with open(AJOUTS, encoding='utf-8') as f:
            d = json.load(f)
    except FileNotFoundError:
        d = {}
    return {k: d.get(k, {}) for k in COLLECTIONS}


def ecrire(d):
    os.makedirs(os.path.dirname(AJOUTS), exist_ok=True)
    with open(AJOUTS + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        json.dump(d, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(AJOUTS + '.tmp', AJOUTS)


class Page(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=SITE, **k)

    def permis(self):
        """Seules les pages ouvertes depuis cette adresse peuvent lire ou écrire."""
        o = self.headers.get('Origin')
        if self.headers.get('Host') in HOTES and (o is None or urlsplit(o).netloc in HOTES):
            return True
        self.send_error(403)

    def envoie(self, corps, type_='application/json; charset=utf-8'):
        if not isinstance(corps, bytes):
            corps = json.dumps(corps, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header('Content-Type', type_)
        self.send_header('Content-Length', str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        super().end_headers()

    def corps(self):
        n = int(self.headers.get('Content-Length') or 0)
        return self.rfile.read(n) if 0 < n <= 32 << 20 else None

    def do_GET(self):
        if not self.permis():
            return
        u = urlsplit(self.path).path
        if u in ('/', '/index.html'):
            with open(os.path.join(SITE, 'index.html'), encoding='utf-8') as f:
                h = f.read()
            return self.envoie(h.replace('</head>', '<script src="/_local/pont.js"></script></head>', 1).encode(), 'text/html; charset=utf-8')
        if u == '/_local/pont.js':
            return self.envoie(PONT.encode(), 'text/javascript; charset=utf-8')
        if u == '/_local/ajouts':
            with verrou:
                return self.envoie(lire())
        m = re.fullmatch(r'/_blob/([0-9a-f]{16}\.(\w+))', u)
        if m:
            try:
                with open(os.path.join(IMAGES, m[1]), 'rb') as f:
                    return self.envoie(f.read(), next((t for t, e in TYPES.items() if e == m[2]), 'application/octet-stream'))
            except FileNotFoundError:
                return self.send_error(404)
        super().do_GET()

    def do_POST(self):
        if not self.permis():
            return
        b, t = self.corps(), self.headers.get('Content-Type', '')
        if b is None:
            return self.send_error(413)
        if self.path == '/_local/image':
            if t not in TYPES:
                return self.send_error(415)
            os.makedirs(IMAGES, exist_ok=True)
            nom = secrets.token_hex(8) + '.' + TYPES[t]
            with open(os.path.join(IMAGES, nom), 'wb') as f:
                f.write(b)
            return self.envoie({'id': nom})
        if self.path == '/_local/doc' and t.startswith('application/json'):
            try:
                r = json.loads(b)
                col, _, ident = r['chemin'].partition('/')
                data = r['data']
                assert col in COLLECTIONS and ident and (data is None or isinstance(data, dict))
            except (ValueError, KeyError, TypeError, AttributeError, AssertionError):
                return self.send_error(400)
            with verrou:
                d = lire()
                if data is None:
                    d[col].pop(ident, None)
                else:
                    d[col][ident] = data
                ecrire(d)
            return self.envoie({'ok': True})
        self.send_error(404)

    def do_DELETE(self):
        if not self.permis():
            return
        m = re.fullmatch(r'/_local/image/([0-9a-f]{16}\.\w+)', self.path)
        if not m:
            return self.send_error(404)
        try:
            os.remove(os.path.join(IMAGES, m[1]))
        except FileNotFoundError:
            pass
        self.envoie({'ok': True})

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    lire()  # signale tout de suite un ajouts.json abîmé
    print(f'Encyclopédie ouverte sur http://localhost:{PORT} (Ctrl+C pour arrêter)')
    try:
        ThreadingHTTPServer(('127.0.0.1', PORT), Page).serve_forever()
    except KeyboardInterrupt:
        pass
