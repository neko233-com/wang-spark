# wang-spark-standalone

[English](README.md) | 简体中文 | [API](docs/api/zh-CN/index.html)

独立可选Spark Standalone REST v1提交/状态**合成回环诊断**子包。
根wang-spark仍只读监控，必须显式导入控制子包。无真实Spark、JAR
运行、用户任务修改、kill、远程凭据、Spark Connect/DataFrame。

- BuildSubmission：独立批准的精确REST地址、制品URI、主类及主节点。
  仅127.0.0.1端点与spark://127.0.0.1:port；词法规范file:/...jar，
  拒绝远程URI、目录穿越和内部Spark deploy launcher；
  有界参数、128..4096MiB及1..16核，固定五项属性，空环境。
  不读取JAR或真实文件，不执行任务。生成有界JSON和绑定端点/正文SHA指纹。
- SubmitLocal：需显式admitted和调用方批准的精确指纹，重建描述后
  比较，拒绝变更或未经授权派发；一次POST，无跳转、重试或重放。
  明确协议成功且安全driver ID或明确拒绝才是已知结果；
  派发后HTTP错误、无效、重复或截断结果标记UnknownOutcome，
  必须核对，不能自动重试。成功回执不等于任务完成。
- StatusLocal：精确driver ID及固定GET，匹配返回ID和状态枚举。
  无自动轮询、kill、任意路径、远程消息/日志导出。
- JSON严格唯一解码键，64KiB/深度8/4096 token/每对象64键，
  线上响应≤128KiB，提交JSON≤48KiB、超时1..60000ms。
  诊断明文仅合成本地端点，绝不能指向真实Spark集群或使用秘密参数。

实际Wang1.0.10 macOS arm64，严格所有权、纯VM/Native各4/4，
独立实际合成报文VM/Native各13/13，未经批准及指纹/制品不匹配
无网络连接，VM/Native精确指纹相同。未访问真实集群、制品或任务。
复现见[英文契约](README.md)。
公开冷安装验收：Spark根/Standalone子包同一eaddbcdb，HTTP精确10438542，
三条v3锁严格检查，锁字节不变；实际已安装VM纯指纹计划无联网，
子包10项来源精确API与独立源码一致，9项双语审阅，确定性检查通过。
未提交任务或访问真实制品，独立缓存已清理。

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
