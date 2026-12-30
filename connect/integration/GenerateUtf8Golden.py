#!/usr/bin/env python3
"""Independent strict UTF-8 varbinary offset fixtures; no Arrow SDK."""
import pathlib,sys
from ArrowFixture import text_stream,utf8_record,arrow
root=pathlib.Path(__file__).resolve().parent.parent
valid=text_stream([utf8_record([b'',b'abc','汉字🙂'.encode(),b'\0x']),utf8_record([b'',b'z'])]).hex()
empty=text_stream([utf8_record([])]).hex()
all_empty=text_stream([utf8_record([b'',b''])]).hex()
bad=[(text_stream([utf8_record([b'x'],offsets_override=[1,1])]),1),(text_stream([utf8_record([b'x',b'y'],offsets_override=[0,2,1])]),2),(text_stream([utf8_record([b'x'],offsets_override=[0,0xffffffff])]),1),(text_stream([utf8_record([b'x'],offsets_override=[0,0])]),1),(text_stream([utf8_record([b'x'],buffer_delta=8)]),1),(text_stream([utf8_record([b'x'],offset_len_delta=-4)]),1),(text_stream([utf8_record([b'\xc0\x80'])]),1),(text_stream([utf8_record([b'\xe6',b'\xb1\x89'])]),2),(text_stream([utf8_record([b'x'],null_count=1)]),1),(text_stream([utf8_record([b'x'])],kind='binary'),1),(text_stream([utf8_record([b'x'])],nullable=True),1),(text_stream([utf8_record([b'x'])],kind='large_utf8'),1),(text_stream([utf8_record([b'x'])],kind='utf8_view'),1),(text_stream([utf8_record([b'x'])],dictionary=True),1),(arrow(1),1)]
s=f'''// Generated independent strict Utf8 fixture.
import "../src/Lib.wang" as SparkConnect;
fn batch(hex:string,rows:int64)->SparkConnect.ArrowBatch {{return new SparkConnect.ArrowBatch{{ResponseId:"fixture",RowCount:rows,StartOffset:0,HasStartOffset:true,Data:Crypto.HexDecodeBytes(hex)}};}}
const Valid:string="{valid}";
@Test
fn ExactUtf8AndEmptyValues(){{
 const result=SparkConnect.DecodeUtf8ArrowColumn(batch(Valid,6),"n",6);Assert(result.Ok&&result.Rows==6&&result.Values.Len()==6);
 AssertEq(result.Values.Get(0),"");AssertEq(result.Values.Get(1),"abc");AssertEq(result.Values.Get(2),"汉字🙂");AssertEq(Crypto.HexEncode(result.Values.Get(3).AsBytes()),"0078");AssertEq(result.Values.Get(4),"");AssertEq(result.Values.Get(5),"z");
 const empty=SparkConnect.DecodeUtf8ArrowColumn(batch("{empty}",0),"n",0);Assert(empty.Ok&&empty.Rows==0&&empty.Values.Len()==0);
 const allEmpty=SparkConnect.DecodeUtf8ArrowColumn(batch("{all_empty}",2),"n",2);Assert(allEmpty.Ok&&allEmpty.Rows==2&&allEmpty.Values.Len()==2&&allEmpty.Values.Get(0)==""&&allEmpty.Values.Get(1)=="");
}}
@Test
fn ExactOffsetsAndPerValueUtf8Reject(){{
 Assert(!SparkConnect.DecodeInt32ArrowColumn(batch(Valid,6),"n",6).Ok);
 Assert(!SparkConnect.DecodeUtf8ArrowColumn(batch(Valid,6),"n",5).Ok);
 Assert(!SparkConnect.DecodeUtf8ArrowColumn(batch(Valid,6),"wrong",6).Ok);
'''
for i,(b,rows) in enumerate(bad):s+=f' const invalid{i}=SparkConnect.DecodeUtf8ArrowColumn(batch("{b.hex()}",{rows}),"n",{rows});Assert(!invalid{i}.Ok&&invalid{i}.Rows==0&&invalid{i}.Values.Len()==0);\n'
s+=' const late=SparkConnect.DecodeUtf8ArrowColumn(batch(Valid+"00",6),"n",6);Assert(!late.Ok&&late.Values.Len()==0);\n}\n'
p=root/'tests/Utf8Scalar.test.wang'
if '--check' in sys.argv:assert p.read_text()==s,'stale UTF8 fixture'
else:p.write_text(s)
