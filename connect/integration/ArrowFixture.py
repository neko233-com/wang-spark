"""Tiny generated Arrow IPC V5 int32 fixture; no SDK or decoder dependency.

Layout based on Apache Arrow 19.0.0 format/Message.fbs and Schema.fbs.
A single nonnullable int32 field n, one value, one record batch, EOS.
Production Wang interface treats bytes as opaque; no Arrow parser.
"""
import struct
class Flat:
    def __init__(self):self.b=bytearray(4)
    def align(self,n,delta=0):self.b.extend(bytes((-len(self.b)-delta)%n))
    def table(self,offsets,size,alignment):
        self.align(2);vt=len(self.b);self.b.extend(struct.pack('<'+'H'*(2+len(offsets)),4+2*len(offsets),size,*offsets));self.align(alignment);t=len(self.b);self.b.extend(bytes(size));self.put('i',t,t-vt);return t
    def put(self,fmt,pos,val):struct.pack_into('<'+fmt,self.b,pos,val)
    def ref(self,pos,target):assert target>pos;self.put('I',pos,target-pos)
    def offsets(self,count):
        self.align(4);pos=len(self.b);self.b.extend(struct.pack('<I',count)+bytes(4*count));return pos
    def structs(self,items):
        self.align(8,4);pos=len(self.b);self.b.extend(struct.pack('<I',len(items)))
        for pair in items:self.b.extend(struct.pack('<qq',*pair))
        return pos
    def string(self,text):
        self.align(4);pos=len(self.b);data=text.encode();self.b.extend(struct.pack('<I',len(data))+data+b'\0');return pos
    def finish(self,root):
        self.put('I',0,root);self.align(8);return bytes(self.b)
def message(header_type,body_len):
    f=Flat();m=f.table([4,6,8,16,0],24,8);f.put('h',m+4,4);f.put('B',m+6,header_type);f.put('q',m+16,body_len);return f,m
def schema(kind="i32",nullable=False,dictionary=False):
    f,m=message(1,0)
    s=f.table([0,4,0,0],8,4);f.ref(m+8,s)
    fields=f.offsets(1);f.ref(s+4,fields)
    field=f.table([4,9 if nullable else 0,8,12,20 if dictionary else 0,16,0],24 if dictionary else 20,4);f.ref(fields+4,field);f.put('B',field+8,3 if kind=='f64' else 5 if kind=='utf8' else 4 if kind=='binary' else 20 if kind=='large_utf8' else 24 if kind=='utf8_view' else 2)
    if nullable:f.put('B',field+9,1)
    name=f.string('n');f.ref(field+4,name)
    if kind in ('utf8','binary','large_utf8','utf8_view'):
        empty=f.table([],4,4);f.ref(field+12,empty)
    elif kind=='f64':
        floating=f.table([4],8,4);f.put('h',floating+4,2);f.ref(field+12,floating)
    else:
        integer=f.table([4,8],12,4);f.put('i',integer+4,64 if kind=='i64' else 32);f.put('B',integer+8,1);f.ref(field+12,integer)
    children=f.offsets(0);f.ref(field+16,children)
    if dictionary:
        dictionary_type=f.table([],4,4);f.ref(field+20,dictionary_type)
    return f.finish(m)
def record(rows=1,width=4):
    f,m=message(3,((rows*width+7)//8)*8)
    r=f.table([8,16,20,0,0],24,8);f.ref(m+8,r);f.put('q',r+8,rows)
    nodes=f.structs([(rows,0)]);f.ref(r+16,nodes)
    buffers=f.structs([(0,0),(0,rows*width)]);f.ref(r+20,buffers)
    return f.finish(m)
def frame(metadata,body=b''):
    assert len(metadata)%8==len(body)%8==0
    return b'\xff'*4+struct.pack('<I',len(metadata))+metadata+body
def arrow(value):
    return frame(schema())+frame(record(),struct.pack('<i',value)+bytes(4))+b'\xff'*4+bytes(4)
def arrow_empty():
    return frame(schema())+frame(record(0))+b'\xff'*4+bytes(4)
def wide(kind,values):
    assert kind in ('i64','f64') and len(values)<=16
    # Float values are supplied as exact IEEE binary64 raw bit patterns.
    data=frame(schema(kind))
    for value in values:data+=frame(record(1,8),struct.pack('<q' if kind=='i64' else '<Q',value))
    if not values:data+=frame(record(0,8))
    return data+b'\xff'*4+bytes(4)

def nullable_record(values,validity,*,omit=False,null_count=None,mask_override=None,offset_delta=0,bitmap_length_delta=0):
    rows=len(values);assert len(validity)==rows and rows<=32
    mask=bytearray((rows+7)//8)
    for i,valid in enumerate(validity):
        if valid:mask[i//8]|=1<<(i%8)
    if mask_override is not None:mask=bytearray(mask_override)
    if omit:mask=bytearray()
    nulls=validity.count(False) if null_count is None else null_count
    padded_mask=bytes(mask)+bytes((-len(mask))%8)
    raw=b''.join(struct.pack('<i',v) for v in values);body=padded_mask+raw+bytes((-len(raw))%8)
    f,m=message(3,len(body));r=f.table([8,16,20,0,0],24,8);f.ref(m+8,r);f.put('q',r+8,rows)
    nodes=f.structs([(rows,nulls)]);f.ref(r+16,nodes)
    buffers=f.structs([(0,len(mask)+bitmap_length_delta),(len(padded_mask)+offset_delta,rows*4)]);f.ref(r+20,buffers)
    return frame(f.finish(m),body)
def nullable(records):
    return frame(schema(nullable=True))+b''.join(records)+b'\xff'*4+bytes(4)

def utf8_record(values,*,offsets_override=None,data_override=None,buffer_delta=0,offset_len_delta=0,null_count=0):
    assert len(values)<=32
    offsets=[0];data=bytearray()
    for v in values:data.extend(v);offsets.append(len(data))
    if offsets_override is not None:offsets=offsets_override
    if data_override is not None:data=bytearray(data_override)
    raw=b''.join(struct.pack('<I',v) for v in offsets);padded=raw+bytes((-len(raw))%8)
    body=padded+bytes(data)+bytes((-len(data))%8)
    f,m=message(3,len(body));r=f.table([8,16,20,0,0],24,8);f.ref(m+8,r);f.put('q',r+8,len(values))
    nodes=f.structs([(len(values),null_count)]);f.ref(r+16,nodes)
    buffers=f.structs([(0,0),(0,len(raw)+offset_len_delta),(len(padded)+buffer_delta,len(data))]);f.ref(r+20,buffers)
    return frame(f.finish(m),body)
def text_stream(records,kind='utf8',nullable=False,dictionary=False):
    return frame(schema(kind,nullable,dictionary))+b''.join(records)+b'\xff'*4+bytes(4)

if __name__=='__main__':
    for v in (7,9):print(v,len(arrow(v)),arrow(v).hex())
