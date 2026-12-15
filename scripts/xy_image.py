import os,sys,io,base64,json,urllib.request as u,urllib.error,uuid
from pathlib import Path
from PIL import Image
class Stop(u.HTTPRedirectHandler):
 def redirect_request(self,*a):return None
if len(sys.argv) not in (3,4):sys.exit('prompt.txt output.png [reference.png]')
key=os.getenv('ZHANGSAN_API_KEY','').strip()
if not key:sys.exit('Missing user environment variable')
p,out=map(Path,sys.argv[1:3]);assert not out.exists()
im=Image.open(sys.argv[3]) if len(sys.argv)==4 else Image.new('RGB',(1024,1024),'white');buf=io.BytesIO();im.save(buf,'PNG')
b=uuid.uuid4().hex;payload=b''
for name,value in [('model',os.getenv('ZHANGSAN_IMAGE_MODEL') or 'gpt-image-2.5-flare'),('prompt',p.read_text('utf-8-sig')),('n','1')]:payload+=f'--{b}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode()
payload+=f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="ref.png"\r\nContent-Type: image/png\r\n\r\n'.encode()+buf.getvalue()+f'\r\n--{b}--\r\n'.encode()
client=u.build_opener(Stop);req=u.Request('https://zhangsan.yun/v1/images/edits',payload,{'Authorization':'Bearer '+key,'Content-Type':'multipart/form-data; boundary='+b})
try:
 with client.open(req,timeout=165) as r:
  print('HTTP',r.status);data=json.load(r)['data'][0]
 if data.get('b64_json'):raw=base64.b64decode(data['b64_json'])
 elif data.get('url','').startswith('https://'):raw=client.open(data['url'],timeout=40).read(32000000)
 else:sys.exit('No image data')
 img=Image.open(io.BytesIO(raw));img.load();img.save(out,'PNG');print(img.size)
except urllib.error.HTTPError as e:
 msg=e.read(2048).decode(errors='ignore').lower();sys.exit('HTTP '+str(e.code)+' '+str([s for s in ('model','quota','invalid','channel','balance','unsupported','token','模型','额度','渠道','令牌') if s in msg]))
except Exception as e:sys.exit(type(e).__name__+' '+type(getattr(e,'reason',None)).__name__)
