#!/usr/bin/env python3
"""Generate deterministic tiny pure schema golden vectors; no external deps."""
import hashlib,pathlib
from ProtocolFixture import request,response,blob,SESSION,OPERATION,SERVER,OTHER,QUERY
from ArrowFixture import arrow_empty
ROOT=pathlib.Path(__file__).resolve().parent.parent
raw=arrow_empty();empty=response(1,blob(2,blob(2,raw)))
script=f'''// Deterministic from independent ProtocolFixture / ArrowFixture.
import "../src/Lib.wang" as SparkConnect;
const Session:string="{SESSION}";const Operation:string="{OPERATION}";const Server:string="{SERVER}";const Other:string="{OTHER}";
@Test
fn ExactPinnedRequestAndAdmission(){{
 const plan=SparkConnect.PrepareExecuteSql(Session,Operation,"fixture","Wang fixture","{QUERY}",1,"");Assert(plan.Ok);AssertEq(plan.PayloadHex,"{request().hex()}");
 const observed=SparkConnect.PrepareExecuteSql(Session,Operation,"fixture","Wang fixture","{QUERY}",1,Server);Assert(observed.Ok);AssertEq(observed.PayloadHex,"{request(SERVER).hex()}");
 Assert(!SparkConnect.PrepareExecuteSql("bad",Operation,"fixture","","SELECT 1",1,"").Ok);Assert(!SparkConnect.PrepareExecuteSql(Session,Operation,"fixture","","",1,"").Ok);Assert(!SparkConnect.PrepareExecuteSql(Session,Operation,"fixture","","SELECT 1",0,"").Ok);
 const rejected=SparkConnect.ExecuteSqlLocal("192.0.2.1:15002",plan,100,8,4096,32768,10);Assert(!rejected.Ok&&!rejected.UnknownOutcome);AssertEq(rejected.Error,"invalid_local_scope");
}}
@Test
fn ExactEmptyArrowAndCaps(){{
 const plan=SparkConnect.PrepareExecuteSql(Session,Operation,"fixture","","SELECT 1 WHERE false",1,Server);
 const frames:List<bytes> = List.New();frames.Push(Crypto.HexDecodeBytes("{empty.hex()}"));
 const result=SparkConnect.DecodeExecuteStream(plan,frames,3,4096,8192,1);Assert(result.Ok&&result.TotalRows==0&&result.Batches.Len()==1);AssertEq(Crypto.Sha256Hex(Crypto.HexEncode(result.Batches.Get(0).Data)),"{hashlib.sha256(raw).hexdigest()}");
 Assert(!SparkConnect.DecodeExecuteStream(plan,frames,3,16,8192,1).Ok);Assert(!SparkConnect.DecodeExecuteStream(plan,frames,3,4096,32,1).Ok);
 const mismatch=SparkConnect.PrepareExecuteSql(Session,Operation,"fixture","","SELECT 1",1,Other);Assert(!SparkConnect.DecodeExecuteStream(mismatch,frames,3,4096,8192,1).Ok);
 frames.Push(Crypto.HexDecodeBytes("00"));const bad=SparkConnect.DecodeExecuteStream(plan,frames,3,4096,8192,1);Assert(!bad.Ok&&bad.Batches.Len()==0);
}}
'''
target=ROOT/'tests/Golden.test.wang'
if __name__=='__main__':
 import sys
 if '--check' in sys.argv:assert target.read_text()==script,'stale fixture'
 else:target.write_text(script)
