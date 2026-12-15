import tempfile,threading,unittest,urllib.request,urllib.error,subprocess,sys,os
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer
SKILL_SCRIPTS=Path(__file__).resolve().parent.parent/'skills'/'bela-one-page-book'/'scripts'
sys.path.insert(0, str(SKILL_SCRIPTS))
from start_reader import ReaderHandler
class ServerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();root=Path(self.tmp.name);(root/'index.html').write_text('demo', encoding='utf-8');(root/'books.json').write_text('private', encoding='utf-8');(root/'reader/pdfjs').mkdir(parents=True);(root/'reader/pdfjs/test.mjs').write_text('export const x=1;', encoding='utf-8')
  self.server=ThreadingHTTPServer(('127.0.0.1',0),partial(ReaderHandler,directory=str(root)));self.server.token='test-token';self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start();self.url=f'http://127.0.0.1:{self.server.server_port}'
 def tearDown(self):self.server.shutdown();self.server.server_close();self.thread.join();self.tmp.cleanup()
 def get(self,path,host=None):
  r=urllib.request.Request(self.url+path,headers={'Host':host} if host else {})
  try:
   with urllib.request.urlopen(r) as f:return f.status,f.headers,f.read()
  except urllib.error.HTTPError as e:return e.code,e.headers,e.read()
 def test_cli_unicode_error(self):
  with tempfile.TemporaryDirectory() as empty:
   env=dict(os.environ,PYTHONIOENCODING='ascii',PYTHONUTF8='0')
   result=subprocess.run([sys.executable,str(SKILL_SCRIPTS/'start_reader.py'),'--directory',empty],capture_output=True,env=env)
   self.assertEqual(result.returncode,2);self.assertIn('目录内没有',result.stderr.decode('utf-8'))
 def test_main(self):self.assertEqual(self.get('/')[0],200)
 def test_module_mime(self):self.assertEqual(self.get('/reader/pdfjs/test.mjs')[1]['Content-Type'],'text/javascript')
 def test_materials_not_served(self):self.assertEqual(self.get('/books.json')[0],404)
 def test_directory_listing_blocked(self):self.assertIn(self.get('/reader/pdfjs/')[0],(403,404))
 def test_path_escape(self):self.assertNotEqual(self.get('/reader/pdfjs/../../books.json')[0],200)
 def test_host_boundary(self):self.assertEqual(self.get('/', 'example.com')[0],403)
 def test_text_import_requires_local_token(self):
  body='一本可阅读的短文。'.encode()
  def post(headers):
   req=urllib.request.Request(self.url+'/api/import-book?format=txt',data=body,headers={'Content-Type':'application/octet-stream',**headers})
   try:
    with urllib.request.urlopen(req) as r:return r.status,r.read()
   except urllib.error.HTTPError as e:return e.code,e.read()
  self.assertEqual(post({})[0],403)
  self.assertEqual(post({'X-Book-Token':'test-token','Origin':'https://elsewhere.example'})[0],403)
  status,payload=post({'X-Book-Token':'test-token','Origin':self.url})
  self.assertEqual(status,200);self.assertEqual(__import__('json').loads(payload)['units'][0]['text'],'一本可阅读的短文。')
if __name__=='__main__':unittest.main()
