#!/usr/bin/env python3
"""Independent Spark REST v1 synthetic monitoring peer, no cluster/network credentials."""
import json,os,pathlib,socket,subprocess,tempfile,threading,time
ROOT=pathlib.Path(__file__).resolve().parent.parent
APP="/api/v1/applications/application_1"
SCOPE=APP+"/2"
DETAIL="?details=false&withSummaries=false"
def app(id="application_1"):
    return {"id":id,"name":"fixture","attempts":[
        {"attemptId":"1","startTimeEpoch":100,"endTimeEpoch":150,"lastUpdatedEpoch":150,"duration":50,"completed":True,"appSparkVersion":"3.5.8"},
        {"attemptId":"2","startTimeEpoch":200,"endTimeEpoch":-1,"lastUpdatedEpoch":250,"duration":-1,"completed":False,"appSparkVersion":"3.5.8"}]}
def job(id=7):
    return {"jobId":id,"name":"fixture","status":"RUNNING","stageIds":[2,3],"numTasks":10,"numActiveTasks":2,"numCompletedTasks":3,"numFailedTasks":1,"numSkippedTasks":0,"numKilledTasks":0}
def stage(attempt=1):
    return {"stageId":2,"attemptId":attempt,"name":"fixture","status":"ACTIVE","numTasks":10,"numActiveTasks":2,"numCompleteTasks":3,"numFailedTasks":1,"numKilledTasks":0,"inputBytes":9007199254740993,"outputBytes":1,"shuffleReadBytes":2,"shuffleWriteBytes":3,"executorRunTime":400}
def request(conn):
    raw=bytearray()
    while not raw.endswith(b"\r\n\r\n"):
        if len(raw)>=16384:raise AssertionError("request cap")
        b=conn.recv(1)
        if not b:raise AssertionError("short request")
        raw.extend(b)
    line,*fields=raw[:-4].decode("ascii").split("\r\n")
    method,path,version=line.split(" ");assert method=="GET" and version=="HTTP/1.1"
    headers={}
    for field in fields:
        k,v=field.split(":",1);k=k.lower();assert k not in headers;headers[k]=v.strip()
    assert "authorization" not in headers and "cookie" not in headers
    assert headers.get("content-length","0")=="0"
    return path
def fixture(mode):
    if mode=="apps":return "/api/v1/applications?limit=3&status=running",[app()]
    if mode in {"app","wrong_app"}:return APP,app("application_2" if mode=="wrong_app" else "application_1")
    if mode in {"jobs","over_list"}:return SCOPE+"/jobs?status=running",[job(),job(8),job(9)] if mode=="over_list" else [job()]
    if mode in {"job","wrong_job","duplicate_json"}:return SCOPE+"/jobs/7",job(8 if mode=="wrong_job" else 7)
    if mode=="stages":return SCOPE+"/stages"+DETAIL+"&status=active",[stage()]
    if mode=="attempts":return SCOPE+"/stages/2"+DETAIL,[stage(0),stage(1)]
    if mode in {"stage","wrong_stage","overflow"}:
        obj=stage(2 if mode=="wrong_stage" else 1)
        if mode=="overflow":obj["inputBytes"]=9223372036854775808
        return SCOPE+"/stages/2/1"+DETAIL,obj
    return "/api/v1/version",{"spark":"3.5.8"}
def peer(listener,mode,errors):
    try:
        conn,_=listener.accept()
        with conn:
            conn.settimeout(3);expected,value=fixture(mode);assert request(conn)==expected
            body=json.dumps(value,separators=(",",":")).encode()
            status=b"200 OK";media=b"application/json";length=len(body)
            if mode=="duplicate_json":body=body[:-1]+b',"jobI\\u0064":7}';length=len(body)
            if mode=="wrong_media":media=b"text/plain"
            if mode=="redirect":status=b"302 Found"
            if mode=="over_status":status=b"503 Service Unavailable"
            if mode=="oversize":length=1048576;body=b""
            if mode=="truncated":body=body[:1]
            if mode=="stall":time.sleep(.25)
            else:
                header=b"HTTP/1.1 "+status+b"\r\nContent-Type: "+media+b"\r\nContent-Length: "+str(length).encode()+b"\r\n"
                if mode=="redirect":header+=b"Location: http://127.0.0.1:9/forbidden\r\n"
                conn.sendall(header+b"\r\n"+body)
        listener.settimeout(.12)
        try:extra,_=listener.accept();extra.close();raise AssertionError("unexpected redirect/retry")
        except TimeoutError:pass
    except BaseException as exc:errors.append(exc)
def main():
    compiler=os.environ.get("WANG_GATE_COMPILER","wang")
    with tempfile.TemporaryDirectory(prefix="wang-spark-peer-") as output:
        subprocess.run([compiler,"build",str(ROOT/"integration/LocalPeer.wang"),"-o",output],check=True,timeout=60)
        native=pathlib.Path(output)/("wang-spark.exe" if os.name=="nt" else "wang-spark");assert native.is_file()
        cases=("version","apps","app","wrong_app","jobs","over_list","job","wrong_job","duplicate_json","stages","attempts","stage","wrong_stage","overflow","wrong_media","redirect","over_status","oversize","truncated","stall")
        for lane in ("vm","native"):
            for mode in cases:
                errors=[]
                with socket.socket() as listener:
                    listener.bind(("127.0.0.1",0));listener.listen(2);listener.settimeout(3)
                    address="127.0.0.1:"+str(listener.getsockname()[1])
                    t=threading.Thread(target=peer,args=(listener,mode,errors));t.start()
                    command=[compiler,"run",str(ROOT/"integration/LocalPeer.wang"),"--",mode,address] if lane=="vm" else [str(native),mode,address]
                    result=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=6)
                    t.join(4);assert not t.is_alive()
                    assert not errors,(lane,mode,str(errors[0]) if errors else "")
                    assert result.returncode==0,(lane,mode,result.returncode)
                    print(lane,mode,"PASS",flush=True)
if __name__=="__main__":main()
