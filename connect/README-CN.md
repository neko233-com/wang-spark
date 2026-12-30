# Wang Spark Connect

可选 `connect` 子模块，实现 Spark v4.0.0 的有限 SQL 关系 ExecutePlan
协议：显式会话、用户、操作、计划和已观察服务端会话标识，严格响应关联，
一次有限 h2c 回环调用，原样返回 Arrow IPC 批次字节。

- `PrepareExecuteSql`：明确不可重连选项，SQL UTF-8 最大8192字节。
  不是只读 SQL 解析器，查询可能产生服务端副作用，调用方必须授权。
- `ExecuteSqlLocal`：仅127.0.0.1，单期限，不转发凭证，不重放、不重连、
  不向远端发送明文。无 TLS 生产支持。
- `DecodeExecuteStream`：最多128消息、每条256KiB、总封装1MiB；
  精确UUID关联、拒绝重复/非法字段、偏移错误和未知响应类型。
  只接受完整终止、无部分结果；失败未知时不重试。
- Arrow 字节与声明行数不等于 Arrow 解码，schema/metrics 保持不透明；
  不隐式解析 Arrow；不实现 DataFrame 引擎、Spark 集群、通用 SQL 分析或真实服务认证。

独立合成 HTTP/2 线协议 VM/原生各17/17；纯测试各2/2，包含准确请求黄金向量、
空批次、边界和会话关联。336字节 Arrow IPC V5 测试流由官方布局生成，
原样字节与哈希验证，无外部 Arrow SDK 解码、无 Spark JVM、无真实集群。
官方精确版本、依赖和复现见 [EN](README.md)。

[中文 API](docs/api/zh-CN/index.html) | [English API](docs/api/en/index.html)

Fresh exact v3 cold consumer Spark Connect source3d2800cd720564795f3d6aee2646906988e7cdc4, grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200, protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2, bytes44e15f7b388dbb69010033fe22d0ef0464b548de (exact explicit named historical dependency, no latest override). Strict9/282/35, actual Mac VM no-network plan and nonloopback refusal. Unchanged lock SHA256 2d20006c9a910290eca35852da8c94aa2cc1471e9517786f901f651274d72852; installed child API9/6 exact direct entries deterministic EN/ZH Check, inventory f98ca08721f4f57e9e596d4f7006f0a71082efe156a023e7aea93531d605eec2. Cache1.3MiB; source actual synthetic17/17 each separate, no live Spark.

### 可选窄范围 Arrow 标量解析

DecodeInt32ArrowColumn(batch, expectedName, maxRows) 显式解析 Arrow IPC V5
单个非空有符号 int32 列，最多256KiB、65536行、128记录批。严格检查
列名、FlatBuffer表及偏移、宽度和对齐、无空值普通记录、缓冲与正文、
声明行数及EOS。拒绝字典、压缩、自定义元信息、其他列/类型及不支持布局，
无部分结果。无通用 Arrow 解码器或外部SDK互操作证明。

纯VM/原生/WBC各2/2，包含负数、int32最大最小、空批及非法元数据；
独立回环实际 H2C 返回后解码7、9，VM/原生各1/1。复现脚本见英文。

### 精确 int64 与 binary64 列

DecodeInt64ArrowColumn 保留完整有符号64位值（包含超过2^53的整数）。
DecodeFloat64ArrowColumn 只接收 DOUBLE，返回 Bits:bytes，每行8字节小端位，
保留负零、无穷及NaN载荷；调用方转浮点可能规范化NaN。共用原有严格非空
V5标量限制，不支持其它布局、部分结果或通用Arrow SDK。
当前显式CWANG=0：宽标量及原int32各VM/WBC 2/2，独立宽线协议VM 2/2；
空PATH构建的Linux x86-64静态产物在Kiri ARM64主机实际目标执行2/2（非物理x64性能）。
无外部原生档案或系统编译器；历史Mac原生验证不等于当前stock0。具体复现与哈希见英文。

Current wide exact v3 cold proof: Spark source90d13c8e8a22d4e70524190bc815073610308c95 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/351/45 and actual no-network VM malformed empty IPC refusal for both wide decoders, empty partial result. Four-row lock unchanged SHA256 9ebffb55672fe565aa2ae043e31f6b3516e4e59dd8605f50e9c211692fde6d12; installed API18/12 exact same entries as direct source, deterministic EN/ZH Check, inventory SHA256 8820b52ac5af4b4fa3cd0f80e29cfc8a7ec36288347e3f4e976f62acd60e322c; isolated cache1.6MiB. Native stock execution separate exact synthetic wire receipt, not cold native test or real Spark.

### 精确可空 int32 列

DecodeNullableInt32ArrowColumn 显式接收一个可空有符号 int32 V5 列，原非空API仍严格拒绝。
Values逐行对齐，Validity为低位优先紧凑位图（1表示非空）、NullCount精确；空槽输出零，
真实零通过位图区分，不暴露被遮盖的输入字节。多记录跨字节边界重组；零空值时位图可省略，
支持全空/全非空。验证计数、长度、对齐、未使用位、声明行数及EOS，失败无部分值/位图。
仍限256KiB/65536行/128批，不支持通用Arrow布局、字典、压缩或多列。
显式CWANG=0受影响纯测试VM/WBC各6/6，独立H2C线协议VM3/3；无真实Spark。
空PATH构建的stock Linux amd64目标产物实际独立线协议3/3（Kiri ARM64主机，非物理x64性能），子进程仅CWANG=0与空PATH；无用户档案或外部编译器。

Current nullable exact v3 cold proof: Spark source154010775c9869662a8b88243f5bd991eefeeef1 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/356/46, actual no-network VM empty malformed IPC rejection and no partial value or mask. Four-row lock unchanged SHA256 98fcdc4cfb81bde991825c58a81450bebb4f0e5787da45f2e48645cf552982bf; installed API20/14 exact same direct entries deterministic EN/ZH Check, inventory SHA256 3661d2ecb86f7685f0f594d9c47e51f5f843b14a4763e5d30e33f9d59070d2f2. Isolated cache1.7MiB; actual stock native wire proof separately scoped, not cold native execution or real Spark.

### 精确非空 UTF-8 列

DecodeUtf8ArrowColumn 显式接收一列非空普通 Utf8 V5，三个规范缓冲：无有效位图、
rows+1 个32位偏移、精确字节数据。偏移从0单调到精确数据长度，逐值验证UTF8；
多字节字符不能被行边界拆开。保留空串、全空串记录、零行、内嵌NUL、多字节及emoji，
零行与单个空串不同。验证全部元数据、正文对齐、记录数、声明行及EOS后才返回逐行字符串，
错误无部分结果。仍限256KiB/65536行/128批，拒绝 nullable/Binary/LargeUtf8/Utf8View/
字典/压缩及其它布局。CWANG=0受影响纯测试各VM/WBC8/8，独立线协议VM及stock Linux
amd64目标原生各4/4（Kiri ARM64主机，非物理性能）。详见英文确切编译器与产物哈希。

Current Utf8 exact v3 cold proof: Spark source44b31427416a5875706662d29be4f5747b71d477 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/359/47, actual no-network VM empty malformed IPC rejection and no partial strings. Four-row lock unchanged SHA256 f451196b240d1877cf913d4703d9f6c4940694a6e928ce23fb035e2d09e93ac1; installed API22/16 exact same direct entries deterministic EN/ZH Check, inventory SHA256 c3674e368117553ce646c13cbabde118dd59bb31338325685fe1d448f11d0fea. Isolated cache1.7MiB; actual stock native wire proof separately scoped, not cold native execution or real Spark.

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
