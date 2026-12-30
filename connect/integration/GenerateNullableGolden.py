#!/usr/bin/env python3
"""Independent nullable scalar V5 bitmap vectors; null payloads intentionally nonzero."""
import pathlib,sys
from ArrowFixture import nullable,nullable_record,arrow
root=pathlib.Path(__file__).resolve().parent.parent
# Two records cross an output byte boundary, second no-null absent bitmap.
values=[7,0,999,-17,8,9,-999,2,3,4,0]
first=nullable_record(values[:7],[True,True,False,True,True,True,False]);second=nullable_record(values[7:],[True]*4,omit=True)
valid=nullable([first,second]).hex()
empty=nullable([nullable_record([],[],omit=True)]).hex()
all_null=nullable([nullable_record([77,-99],[False,False])]).hex()
all_valid=nullable([nullable_record([0,17],[True,True])]).hex()
bad=[nullable([nullable_record([1],[False],omit=True)]),nullable([nullable_record([1],[False],null_count=0)]),nullable([nullable_record([1],[True],mask_override=b'\x81')]),nullable([nullable_record([1],[True],offset_delta=8)]),nullable([nullable_record([1],[True],bitmap_length_delta=1)]),arrow(1)]
s=f'''// Generated independent nullable fixture.
import "../src/Lib.wang" as SparkConnect;
fn batch(hex:string,rows:int64)->SparkConnect.ArrowBatch {{return new SparkConnect.ArrowBatch{{ResponseId:"fixture",RowCount:rows,StartOffset:0,HasStartOffset:true,Data:Crypto.HexDecodeBytes(hex)}};}}
const Valid:string="{valid}";
@Test
fn NullableMixedAndCanonicalMasks(){{
 const result=SparkConnect.DecodeNullableInt32ArrowColumn(batch(Valid,11),"n",11);Assert(result.Ok&&result.Rows==11&&result.NullCount==2&&result.Values.Len()==11&&result.Validity.Len()==2);
 AssertEq(result.Validity[0],187);AssertEq(result.Validity[1],7);
'''
for idx,value in enumerate(values):s+=f' AssertEq(result.Values.Get({idx}),{0 if idx in (2,6) else value});\n'
s+=f''' const empty=SparkConnect.DecodeNullableInt32ArrowColumn(batch("{empty}",0),"n",0);Assert(empty.Ok&&empty.Rows==0&&empty.Validity.Len()==0);
 const allNull=SparkConnect.DecodeNullableInt32ArrowColumn(batch("{all_null}",2),"n",2);Assert(allNull.Ok&&allNull.NullCount==2&&allNull.Values.Get(0)==0&&allNull.Values.Get(1)==0&&allNull.Validity[0]==0);
 const allValid=SparkConnect.DecodeNullableInt32ArrowColumn(batch("{all_valid}",2),"n",2);Assert(allValid.Ok&&allValid.NullCount==0&&allValid.Validity[0]==3);
}}
@Test
fn NullableMalformedNoPartial(){{
 Assert(!SparkConnect.DecodeInt32ArrowColumn(batch(Valid,11),"n",11).Ok);
 Assert(!SparkConnect.DecodeNullableInt32ArrowColumn(batch(Valid,11),"n",10).Ok);
 Assert(!SparkConnect.DecodeNullableInt32ArrowColumn(batch(Valid,11),"wrong",11).Ok);
'''
for i,b in enumerate(bad):s+=f' const invalid{i}=SparkConnect.DecodeNullableInt32ArrowColumn(batch("{b.hex()}",1),"n",1);Assert(!invalid{i}.Ok&&invalid{i}.Rows==0&&invalid{i}.Values.Len()==0&&invalid{i}.Validity.Len()==0);\n'
s+=' const late=SparkConnect.DecodeNullableInt32ArrowColumn(batch(Valid+"00",11),"n",11);Assert(!late.Ok&&late.Values.Len()==0&&late.Validity.Len()==0);\n}\n'
p=root/'tests/NullableScalar.test.wang'
if '--check' in sys.argv:assert p.read_text()==s,'stale nullable fixture'
else:p.write_text(s)
