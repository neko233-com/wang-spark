# wang-spark

[English](README.md) | 简体中文 | [API](docs/api/zh-CN/index.html)

Wang 实现的有界 Spark REST v1 只读监控。当前仅显式可信合成IPv4
回环HTTP端点，**不是Spark计算引擎、Spark Connect/DataFrame/gRPC、
任务提交器或生产远程认证客户端**。

- GetVersionLocal：版本；ListApplicationsLocal/GetApplicationLocal：
  应用及attempt元数据，区分精确应用ID、尝试ID、完成状态及毫秒时间。
- ListJobsLocal/GetJobLocal：严格应用/尝试路径，保留任务状态、
  数量及stage IDs，单个详情核对返回ID。
- ListStagesLocal/ListStageAttemptsLocal/GetStageAttemptLocal：
  阶段及尝试精确身份，details=false、withSummaries=false，
  保留任务计数、有符号64位输入输出shuffle字节及执行毫秒数。
- DecodeApplications/DecodeJobs/DecodeStages：严格有界JSON，
  拒绝重复解码键、错误身份、超限、小数指数及越界整数，不返回部分。
  512KiB文档，深度24、65536 token、每对象256键，
  列表≤256、每应用尝试≤32、任务阶段ID≤256。
- 仅127.0.0.1:port，受限ASCII ID，不支持任意路径或参数、
  凭据、自动跳转和重试；HTTP200 JSON及明确不确定结果。
  Spark历史保留策略可能省略旧数据，非完整历史或跨端点一致快照。

实际精确 Wang1.0.10 macOS arm64，严格所有权，纯元数据测试
VM/Native各4/4；独立Python回环报文VM/Native各20/20，
包含错误ID、重复JSON、超限、非正确媒体/状态、跳转、截断、超时、
精确9007199254740993指标。未使用真实集群、账号或超大数据。
参见[英文契约及命令](README.md)、[PLAN](PLAN.md)。
精确HTTP依赖冷安装及严格检查/VM4/4，v3锁字节不变；API真实检查
51项声明，19项双语语义审阅，32项仅结构，两种语言锚点及确定性检查通过。
可选[原生TLS1.3监控子包](https/README-CN.md)，共享封闭目标构造及
版本解码；内部任意路径传输助手为私有，根包明文接口仍只允许本地诊断。
原生Kiri Linux x64实际19/19；根包共享范围重构VM/Native各5/5及
本地20/20，私有传输编译拒绝。根API48/21审阅，TLS子包8/8双语。

可选[Standalone诊断子包](standalone/README-CN.md)独立明确批准计划、
精确指纹及一次合成回环POST提交与GET状态；无真实任务、JAR读取运行、
kill、任意属性环境、跳转及重试。实际VM/Native各4/4和报文13/13，
批准指纹跨后端一致，未批准连接不发出。

- Optional separate [Spark Connect SQL relation client](connect/README.md), official v4.0.0 exact protocol, bounded one local h2c finite ExecutePlan, raw Arrow IPC bytes (optional narrow int32 decoder; not general Arrow/engine). Independent synthetic17/17 VM/native and pure2/2 per lane. No TLS, live Spark, automatic reattach or replay. SQL may have side effects; test only synthetic.
- 可选独立 [Spark Connect SQL 模块](connect/README-CN.md)，v4.0.0 精确协议、有限回环h2c调用、原始Arrow字节，另有窄范围int32列解析，非数据引擎。独立合成双通道各17/17，非真实集群。

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
