#!/usr/bin/env python3
"""Synthetic standalone submission/status wire, never executes an artifact."""
import json,os,pathlib,socket,subprocess,tempfile,threading
ROOT=pathlib.Path(__file__).resolve().parent.parent
def take(sock,n):
    data=bytearray()
    while len(data)<n:
        part=sock.recv(n-len(data))
        if not part:raise AssertionError("incomplete body")
        data.extend(part)
    return bytes(data)
def peer(listener,mode,errors):
    try:
        local_refusal=mode in {"denied","fingerprint_mismatch","artifact_mismatch"}
        listener.settimeout(1 if local_refusal else 3)
        try:conn,_=listener.accept()
        except TimeoutError:
            if local_refusal:return
            raise
        with conn:
            if local_refusal:raise AssertionError("unapproved dispatch")
            conn.settimeout(2);head=bytearray()
            while not head.endswith(b"\r\n\r\n"):
                if len(head)>=16384:raise AssertionError("header cap")
                head.extend(take(conn,1))
            req,*raw=head[:-4].decode("ascii").split("\r\n")
            fields={}
            for line in raw:
                k,v=line.split(":",1);k=k.lower();assert k not in fields;fields[k]=v.strip()
            assert "authorization" not in fields and "cookie" not in fields
            n=int(fields.get("content-length","0"));assert n<4096
            body=take(conn,n)
            if mode.startswith("status"):
                assert req=="GET /v1/submissions/status/driver-fixture HTTP/1.1" and not body
                value={"action":"SubmissionStatusResponse","submissionId":"different" if mode=="status_wrong" else "driver-fixture","driverState":"RUNNING","serverSparkVersion":"3.5.8","success":mode!="status_notfound"}
            else:
                assert req=="POST /v1/submissions/create HTTP/1.1"
                assert fields["content-type"]=="application/json;charset=UTF-8"
                parsed=json.loads(body)
                assert parsed=={"action":"CreateSubmissionRequest","appResource":"file:/fixtures/task.jar","mainClass":"example.Fixture","clientSparkVersion":"3.5.8","appArgs":["10","fixture arg"],"environmentVariables":{},"sparkProperties":{"spark.master":"spark://127.0.0.1:7077","spark.app.name":"fixture","spark.submit.deployMode":"cluster","spark.driver.memory":"512m","spark.driver.cores":"1"}}
                value={"action":"CreateSubmissionResponse","serverSparkVersion":"3.5.8","success":mode!="rejected","submissionId":None if mode=="rejected" else "driver-fixture"}
                # An accepted HTTP request is only a synthetic receipt; no JAR is ever opened.
            status=b"200 OK";extra=b"";payload=json.dumps(value).encode();declared=len(payload)
            if mode=="duplicate_json":payload=payload[:-1]+b',"succ\\u0065ss":true}';declared=len(payload)
            if mode=="malformed":payload=b"{}";declared=len(payload)
            if mode=="http_503":status=b"503 Service Unavailable"
            if mode=="redirect":status=b"302 Found";extra=b"Location: http://127.0.0.1:9/forbidden\r\n";payload=b"";declared=0
            if mode=="truncated":payload=payload[:1]
            conn.sendall(b"HTTP/1.1 "+status+b"\r\n"+extra+b"Content-Type: application/json\r\nContent-Length: "+str(declared).encode()+b"\r\n\r\n"+payload)
        listener.settimeout(.15)
        try:extra_conn,_=listener.accept();extra_conn.close();raise AssertionError("unexpected retry")
        except TimeoutError:pass
    except BaseException as exc:errors.append(exc)
def main():
    compiler=os.environ.get("WANG_GATE_COMPILER","wang")
    with tempfile.TemporaryDirectory(prefix="wang-spark-submit-peer-") as output:
        subprocess.run([compiler,"build",str(ROOT/"integration/LocalPeer.wang"),"-o",output],check=True,timeout=60)
        native=pathlib.Path(output)/("wang-spark-standalone.exe" if os.name=="nt" else "wang-spark-standalone");assert native.is_file()
        fixed=["fingerprint_only","127.0.0.1:6066"]
        vm=subprocess.check_output([compiler,"run",str(ROOT/"integration/LocalPeer.wang"),"--",*fixed],cwd=ROOT,timeout=6).strip()
        aot=subprocess.check_output([str(native),*fixed],cwd=ROOT,timeout=6).strip()
        assert vm==aot and len(vm)==64 and all(c in b"0123456789abcdef" for c in vm),"cross-lane approval fingerprint mismatch"
        print("VM/native identical synthetic approval fingerprint PASS",flush=True)
        cases=("create","rejected","http_503","malformed","duplicate_json","redirect","truncated","status","status_wrong","status_notfound","denied","fingerprint_mismatch","artifact_mismatch")
        if os.environ.get("WANG_STANDALONE_FINGERPRINT_ONLY")=="1":return
        for lane in ("vm","native"):
            for mode in cases:
                errors=[]
                with socket.socket() as listener:
                    listener.bind(("127.0.0.1",0));listener.listen(2)
                    endpoint="127.0.0.1:"+str(listener.getsockname()[1])
                    t=threading.Thread(target=peer,args=(listener,mode,errors));t.start()
                    command=[compiler,"run",str(ROOT/"integration/LocalPeer.wang"),"--",mode,endpoint] if lane=="vm" else [str(native),mode,endpoint]
                    result=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=6)
                    t.join(4);assert not t.is_alive();assert not errors,(lane,mode,str(errors[0]) if errors else "")
                    assert result.returncode==0,(lane,mode,result.returncode)
                    print(lane,mode,"PASS",flush=True)
if __name__=="__main__":main()
