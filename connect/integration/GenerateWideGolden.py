#!/usr/bin/env python3
"""Independent exact full-width Arrow V5 synthetic streams, no SDK."""
import pathlib,sys
from ArrowFixture import wide,arrow
ROOT=pathlib.Path(__file__).resolve().parent.parent
ints=[-9223372036854775808,9223372036854775807,9007199254740993,-9007199254740993]
bits=[0x8000000000000000,0x3ff8000000000000,0x7ff8000000000123,0x7ff0000000000000,0xfff0000000000000]
i=wide('i64',ints).hex();f=wide('f64',bits).hex()
script=f'''// Independent deterministic full-width Arrow V5 fixtures.
import "../src/Lib.wang" as SparkConnect;
import Binary;
const IntHex:string="{i}";const FloatHex:string="{f}";
fn batch(hex:string,rows:int64)->SparkConnect.ArrowBatch{{return new SparkConnect.ArrowBatch{{ResponseId:"fixture",RowCount:rows,StartOffset:0,HasStartOffset:true,Data:Crypto.HexDecodeBytes(hex)}};}}
@Test
fn FullWidthSignedAndExactFloatBits(){{
 const ints=SparkConnect.DecodeInt64ArrowColumn(batch(IntHex,4),"n",4);Assert(ints.Ok&&ints.Rows==4&&ints.Values.Len()==4);
'''
for j,v in enumerate(ints):
 literal='(-9223372036854775807 as int64)-1' if v==-2**63 else f'{v} as int64'
 script+=f' AssertEq(ints.Values.Get({j}),{literal});\n'
script+=' const floats=SparkConnect.DecodeFloat64ArrowColumn(batch(FloatHex,5),"n",5);Assert(floats.Ok&&floats.Rows==5&&floats.Bits.Len()==40);\n'
for j,v in enumerate(bits):script+=f' AssertEq(Binary.read_uint64_le(floats.Bits,{j*8}),{v} as uint64);\n'
script+=f''' const empty=SparkConnect.DecodeInt64ArrowColumn(batch("{wide('i64',[]).hex()}",0),"n",0);Assert(empty.Ok&&empty.Rows==0);
}}
@Test
fn ExactTypeWidthAndWholeCollectionReject(){{
 Assert(!SparkConnect.DecodeInt32ArrowColumn(batch(IntHex,4),"n",8).Ok);
 Assert(!SparkConnect.DecodeFloat64ArrowColumn(batch(IntHex,4),"n",8).Ok);
 Assert(!SparkConnect.DecodeInt64ArrowColumn(batch(FloatHex,5),"n",8).Ok);
 Assert(!SparkConnect.DecodeInt64ArrowColumn(batch("{arrow(7).hex()}",1),"n",8).Ok);
 Assert(!SparkConnect.DecodeInt64ArrowColumn(batch(IntHex,4),"n",3).Ok);
 const bad=SparkConnect.DecodeFloat64ArrowColumn(batch(FloatHex+"00",5),"n",8);Assert(!bad.Ok&&bad.Rows==0&&bad.Bits.Len()==0);
 const short=SparkConnect.DecodeInt64ArrowColumn(batch(IntHex.Substr(0,IntHex.Len()-2),4),"n",8);Assert(!short.Ok&&short.Values.Len()==0);
}}
'''
target=ROOT/'tests/WideScalar.test.wang'
if '--check' in sys.argv:assert target.read_text()==script,'stale wide fixture'
else:target.write_text(script)
