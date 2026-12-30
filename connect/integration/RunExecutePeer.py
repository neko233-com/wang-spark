#!/usr/bin/env python3
"""Independent HTTP/2 wire framing and generated official-schema fixture, no Spark JVM."""
import hashlib,os,pathlib,socket,subprocess,tempfile,threading,tomllib
from ArrowFixture import arrow
from ProtocolFixture import request,messages,PATH,query_for,arrow_for
ROOT=pathlib.Path(__file__).resolve().parent.parent
PREFACE=b'PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n'
MODES=('ok','complete','missing_offset','wrong_session','wrong_operation','wrong_server','duplicate_response','wrong_offset','duplicate_field','noncanonical','unknown','malformed_batch','missing_arrow','row_limit','after_complete','grpc_error','truncated_grpc','wide_int64','wide_float64','nullable_int32','utf8_text')
def take(sock,n):
 out=bytearray()
 while len(out)<n:
  piece=sock.recv(n-len(out));assert piece;out.extend(piece)
 return bytes(out)
def read_frame(sock):
 h=take(sock,9);n=int.from_bytes(h[:3],'big');assert n<=65536;return h[3],h[4],int.from_bytes(h[5:],'big'),take(sock,n)
def frame(t,f,s,d=b''):return len(d).to_bytes(3,'big')+bytes([t,f])+s.to_bytes(4,'big')+d
def literal(name,value):
 name=name.encode();value=value.encode();assert len(name)<128 and len(value)<128
 return b'\0'+bytes([len(name)])+name+bytes([len(value)])+value
def envelope(data):return b'\0'+len(data).to_bytes(4,'big')+data
def peer(sock,mode,endpoint):
 assert take(sock,24)==PREFACE
 t,f,s,d=read_frame(sock);assert (t,f,s)==(4,0,0)
 sock.sendall(frame(4,0,0));seen=False
 for _ in range(8):
  t,f,s,d=read_frame(sock)
  if t==4:assert (f,s,d)==(1,0,b'')
  elif t==1:assert not seen and (f,s)==(4,1) and PATH in d and endpoint.encode() in d;seen=True
  elif t==0:assert seen and (f,s)==(1,1) and d==envelope(request(query=query_for(mode)));break
  else:raise AssertionError((t,f,s,d))
 else:raise AssertionError('missing request')
 start=frame(1,4,1,b'\x88'+literal('content-type','application/grpc'))
 wire=b''.join(envelope(m) for m in messages(mode))
 if mode=='truncated_grpc':wire=b'\0\0\0\0\x07x'
 # Deliberately split envelope header and payload across DATA frames.
 raw=start+b''.join(frame(0,0,1,p) for p in (wire[:3],wire[3:17],wire[17:]) if p)+frame(1,5,1,literal('grpc-status','7' if mode=='grpc_error' else '0'))
 sock.sendall(raw[:11]);sock.sendall(raw[11:])
 remainder=bytearray()
 while True:
  try:data=sock.recv(4096)
  except ConnectionResetError:break
  if not data:break
  remainder.extend(data);assert len(remainder)<65536
 offset=0
 while offset+9<=len(remainder):
  n=int.from_bytes(remainder[offset:offset+3],'big');assert remainder[offset+3] in (4,6,8),'unexpected replay';offset+=9+n
 assert offset==len(remainder)
def run_case(base,mode):
 with socket.socket() as listener:
  listener.bind(('127.0.0.1',0));listener.listen(2);listener.settimeout(4);endpoint=f'127.0.0.1:{listener.getsockname()[1]}'
  child_env={'CWANG':'0','PATH':''} if os.environ.get('WANG_GATE_BINARY') and os.name!='nt' else None
  cmd=subprocess.Popen(base+[mode,endpoint,request(query=query_for(mode)).hex(),hashlib.sha256(arrow_for(mode,0)).hexdigest(),hashlib.sha256(arrow_for(mode,1)).hexdigest()],cwd=ROOT,env=child_env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  try:
   conn,_=listener.accept()
   with conn:conn.settimeout(4);peer(conn,mode,endpoint)
   out,err=cmd.communicate(timeout=5);assert cmd.returncode==0 and ('PASS '+mode).encode() in out,(mode,out,err)
   listener.settimeout(.05)
   try:extra,_=listener.accept();extra.close();raise AssertionError('unexpected reconnect')
   except TimeoutError:pass
  finally:
   if cmd.poll() is None:
    cmd.terminate()
    try:cmd.communicate(timeout=2)
    except subprocess.TimeoutExpired:cmd.kill();cmd.communicate(timeout=2)
if __name__=='__main__':
 assert os.environ.get('CWANG')=='0','default pure validation must explicitly use CWANG=0'
 selected=os.environ.get('WANG_GATE_MODE',','.join(MODES)).split(',');assert selected and all(mode in MODES for mode in selected)
 compiler=os.environ.get('WANG_GATE_COMPILER','wang')
 lane=os.environ.get('WANG_GATE_LANE','vm');assert lane in ('vm','native')
 existing=os.environ.get('WANG_GATE_BINARY')
 if existing:
  assert lane=='native'
  for mode in selected:run_case([str(pathlib.Path(existing).resolve(strict=True))],mode);print('native',mode,'PASS',flush=True)
 else:
  project=pathlib.Path(os.environ["WANG_GATE_PROJECT"]).resolve(strict=True)
  assert project.is_dir() and (project/"wang.toml").is_file(),"exact ordinary consumer project required"
  package=tomllib.loads((project/"wang.toml").read_text())["package"]["name"]
  subprocess.run([compiler,"check",str(project),"--ownership"],check=True,timeout=30)
  if lane=='vm':
   for mode in selected:run_case([compiler,'run',str(project),'--'],mode);print('vm',mode,'PASS',flush=True)
  else:
   with tempfile.TemporaryDirectory(prefix='spark-connect-peer-') as tmp:
    out=pathlib.Path(tmp)/'native';subprocess.run([compiler,'build-bin',str(project),'--no-plugins','-o',str(out)],check=True,timeout=60)
    exe=out/(package+'.exe' if os.name=='nt' else package)
    for mode in selected:run_case([str(exe)],mode);print('native',mode,'PASS',flush=True)
