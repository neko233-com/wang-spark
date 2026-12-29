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
def schema():
    f,m=message(1,0)
    s=f.table([0,4,0,0],8,4);f.ref(m+8,s)
    fields=f.offsets(1);f.ref(s+4,fields)
    field=f.table([4,0,8,12,0,16,0],20,4);f.ref(fields+4,field);f.put('B',field+8,2)
    name=f.string('n');f.ref(field+4,name)
    integer=f.table([4,8],12,4);f.put('i',integer+4,32);f.put('B',integer+8,1);f.ref(field+12,integer)
    children=f.offsets(0);f.ref(field+16,children)
    return f.finish(m)
def record(rows=1):
    f,m=message(3,8 if rows else 0)
    r=f.table([8,16,20,0,0],24,8);f.ref(m+8,r);f.put('q',r+8,rows)
    nodes=f.structs([(rows,0)]);f.ref(r+16,nodes)
    buffers=f.structs([(0,0),(0,4 if rows else 0)]);f.ref(r+20,buffers)
    return f.finish(m)
def frame(metadata,body=b''):
    assert len(metadata)%8==len(body)%8==0
    return b'\xff'*4+struct.pack('<I',len(metadata))+metadata+body
def arrow(value):
    return frame(schema())+frame(record(),struct.pack('<i',value)+bytes(4))+b'\xff'*4+bytes(4)
def arrow_empty():
    return frame(schema())+frame(record(0))+b'\xff'*4+bytes(4)
if __name__=='__main__':
    for v in (7,9):print(v,len(arrow(v)),arrow(v).hex())
