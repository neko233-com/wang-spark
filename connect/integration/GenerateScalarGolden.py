#!/usr/bin/env python3
"""Independent tiny Arrow IPC V5 signed int32 fixtures and mutation vectors."""
import pathlib,struct,sys
from ArrowFixture import arrow,arrow_empty,frame,schema,record
ROOT=pathlib.Path(__file__).resolve().parent.parent
def field(buf,t,i):
    vt=t-struct.unpack_from('<i',buf,t)[0];size=struct.unpack_from('<H',buf,vt)[0]
    assert 4+2*i<size
    off=struct.unpack_from('<H',buf,vt+4+2*i)[0]
    return t+off if off else -1
def ref(buf,p):return p+struct.unpack_from('<I',buf,p)[0]
base=arrow(7);sm=base[8:8+struct.unpack_from('<I',base,4)[0]];message=struct.unpack_from('<I',sm,0)[0];st=ref(sm,field(sm,message,2));fv=ref(sm,field(sm,st,1));ft=ref(sm,fv+4);it=ref(sm,field(sm,ft,3))
rec_start=8+len(sm);rm=base[rec_start+8:rec_start+8+struct.unpack_from('<I',base,rec_start+4)[0]]
rt=ref(rm,field(rm,struct.unpack_from('<I',rm,0)[0],2));nodes=ref(rm,field(rm,rt,1));buffers=ref(rm,field(rm,rt,2))
mutations=[
 (0,0), # marker
 (4,255), # invalid metadata length/alignment
 (8,255), # invalid root
 (8+message,0), # corrupt vtable offset
 (8+field(sm,message,0),3), # previous V4 metadata version
 (8+field(sm,ft,2),3), # unsupported union type
 (8+field(sm,it,0),64), # wrong bitwidth
 (8+field(sm,it,1),0), # unsigned
 (rec_start+8+nodes+12,1), # null count nonzero
 (rec_start+8+buffers+28,3), # buffer length mismatch
 (len(base)-8,0), # EOS corrupt
]
# Vtable nullable slot originally absent, deliberately set an unused byte at
# Field object offset9 and its vtable entry; two edits, exactly nullable schema.
vt=ft-struct.unpack_from('<i',sm,ft)[0]
multi=frame(schema())+frame(record(),struct.pack('<i',-2147483648)+bytes(4))+frame(record(),struct.pack('<i',2147483647)+bytes(4))+b'\xff'*4+bytes(4)
duplicate_schema=frame(schema())+base
no_schema=frame(record(),struct.pack('<i',7)+bytes(4))+b'\xff'*4+bytes(4)
script=f'''// Deterministically generated from ArrowFixture.py.
import "../src/Lib.wang" as SparkConnect;
const Base:string="{base.hex()}";
fn batch(hex:string,rows:int64)->SparkConnect.ArrowBatch{{return new SparkConnect.ArrowBatch{{ResponseId:"fixture",RowCount:rows,StartOffset:0,HasStartOffset:true,Data:Crypto.HexDecodeBytes(hex)}};}}
fn reject(data:bytes,rows:int64){{const r=SparkConnect.DecodeInt32ArrowColumn(batch(Crypto.HexEncode(data),rows),"n",16);Assert(!r.Ok&&r.Rows==0&&r.Values.Len()==0);}}
@Test
fn ExactSignedInt32ScalarStreams(){{
 const one=SparkConnect.DecodeInt32ArrowColumn(batch(Base,1),"n",1);Assert(one.Ok&&one.Rows==1&&one.Values.Len()==1);AssertEq(one.Values.Get(0),7);
 const neg=SparkConnect.DecodeInt32ArrowColumn(batch("{arrow(-17).hex()}",1),"n",1);Assert(neg.Ok);AssertEq(neg.Values.Get(0),-17);
 const multiple=SparkConnect.DecodeInt32ArrowColumn(batch("{multi.hex()}",2),"n",2);Assert(multiple.Ok&&multiple.Values.Len()==2);AssertEq(multiple.Values.Get(0),-2147483648);AssertEq(multiple.Values.Get(1),2147483647);
 const empty=SparkConnect.DecodeInt32ArrowColumn(batch("{arrow_empty().hex()}",0),"n",0);Assert(empty.Ok&&empty.Rows==0&&empty.Values.Len()==0);
}}
@Test
fn StrictArrowScalarRejections(){{
 Assert(!SparkConnect.DecodeInt32ArrowColumn(batch(Base,1),"different",16).Ok);Assert(!SparkConnect.DecodeInt32ArrowColumn(batch(Base,2),"n",16).Ok);Assert(!SparkConnect.DecodeInt32ArrowColumn(batch(Base,1),"n",0).Ok);
 const base=Crypto.HexDecodeBytes(Base);reject(base.Slice(0,base.Len()-1),1);reject(base.Slice(0,base.Len()-8),1);reject(Crypto.HexDecodeBytes(Base+"00"),1);
 reject(Crypto.HexDecodeBytes("{duplicate_schema.hex()}"),1);reject(Crypto.HexDecodeBytes("{no_schema.hex()}"),1);
'''
for i,(off,val) in enumerate(mutations):script+=f' const m{i}=Crypto.HexDecodeBytes(Base);m{i}[{off}]={val};reject(m{i},1);\n'
script+=f' const nullable=Crypto.HexDecodeBytes(Base);nullable[{8+vt+6}]=9;nullable[{8+ft+9}]=1;reject(nullable,1);\n}}\n'
target=ROOT/'tests/Scalar.test.wang'
if '--check' in sys.argv:assert target.read_text()==script,'stale scalar fixtures'
else:target.write_text(script)
