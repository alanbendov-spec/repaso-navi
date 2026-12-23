import http.server, json, os, time
D=os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def do_POST(s):
        n=int(s.headers.get('Content-Length',0)); d=json.loads(s.rfile.read(n) or b'{}')
        d['tipo']=s.path.strip('/'); d['hora']=time.strftime('%H:%M:%S')
        with open(os.path.join(D,'resultados.jsonl'),'a') as f: f.write(json.dumps(d,ensure_ascii=False)+'\n')
        s.send_response(204); s.end_headers()
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer(('127.0.0.1',8766),H).serve_forever()
