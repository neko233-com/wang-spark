"""Independent proto3 wire encoder for exact Apache Spark Connect v4.0.0 fixture."""
from ArrowFixture import arrow
SESSION='00112233-4455-6677-8899-aabbccddeeff'
OPERATION='11112233-4455-6677-8899-aabbccddeeff'
SERVER='22222233-4455-6677-8899-aabbccddeeff'
OTHER='33332233-4455-6677-8899-aabbccddeeff'
QUERY='SELECT 7 AS n UNION ALL SELECT 9 AS n'
PATH=b'/spark.connect.SparkConnectService/ExecutePlan'
def varint(n):
    assert 0<=n<2**64
    out=bytearray()
    while n>=128:out.append((n&127)|128);n>>=7
    out.append(n);return bytes(out)
def val(field,value):return varint(field*8)+varint(value)
def blob(field,value):
    if isinstance(value,str):value=value.encode()
    return varint(field*8+2)+varint(len(value))+value
def request(observed=''):
    user=blob(1,'fixture')+blob(2,'Wang fixture')
    relation=blob(1,val(2,1))+blob(10,blob(1,QUERY))
    return blob(1,SESSION)+blob(2,user)+blob(3,blob(1,relation))+blob(4,'wang-spark-connect/0.1')+blob(5,blob(1,b''))+blob(6,OPERATION)+(blob(8,observed) if observed else b'')
SCHEMA=blob(21,blob(1,blob(1,'n')+blob(2,blob(6,b''))))
def response(i,payload,session=SESSION,operation=OPERATION,server=SERVER):
    return blob(1,session)+payload+blob(12,operation)+blob(13,f'{i:08x}-4455-6677-8899-aabbccddeeff')+blob(15,server)
def batch(value,offset,rows=1):
    return blob(2,(val(1,rows) if rows else b'')+blob(2,arrow(value))+(val(3,offset) if offset is not None else b''))
def messages(mode):
    first=response(1,batch(7,0)+blob(7,SCHEMA));second=response(2,batch(9,1));metrics=response(3,blob(4,b''));complete=response(4,blob(14,b''))
    if mode=='ok':return [first,second,metrics]
    if mode=='complete':return [first,second,metrics,complete]
    if mode=='missing_offset':return [response(1,batch(7,None)),response(2,batch(9,None))]
    if mode=='wrong_session':return [response(1,batch(7,0),session=OTHER)]
    if mode=='wrong_operation':return [response(1,batch(7,0),operation=OTHER)]
    if mode=='wrong_server':return [first,response(2,batch(9,1),server=OTHER)]
    if mode=='duplicate_response':return [first,response(1,batch(9,1))]
    if mode=='wrong_offset':return [first,response(2,batch(9,2))]
    if mode=='duplicate_field':return [first+blob(1,SESSION)]
    if mode=='noncanonical':return [b'\x8a\x00'+first[1:]]
    if mode=='unknown':return [response(1,blob(5,b'opaque'))]
    if mode=='malformed_batch':return [response(1,blob(2,val(1,1)+blob(2,b'x')+blob(2,b'y')))]
    if mode=='missing_arrow':return [metrics]
    if mode=='row_limit':return [first,second]
    if mode=='after_complete':return [first,complete,second]
    if mode=='grpc_error':return [first]
    if mode=='truncated_grpc':return []
    raise ValueError(mode)
