# wang-spark-https

[English](README.md) | 简体中文 | [API](docs/api/zh-CN/index.html)

原生Linux x64 musl可选已验证TLS1.3 Spark REST v1只读监控，
根包保持无TLS。共用封闭操作及精确目标构造、严格应用尝试任务阶段
元数据，不接受任意路径。调用方独立设定可信Host、名称、数字IPv4端点
和DER CA；先认证TLS1.3及HTTP1.1再发送GET，无DNS、凭据输入、
跳转、重放、降级明文或系统CA。根包512KiB、精确int64、唯一解码键、
列表及身份限制不变，超限错误无部分。不是Spark ACL身份认证、
真实Spark集群、任务提交、Spark Connect/DataFrame或其他原生TLS目标。
只使用独立合成本地报文测试。

实际 Kiri Linux x64 静态19/19：八种监控路径、精确2^53+1指标、
错误ID、超限重复JSON、错误CA名称、域名不匹配及非法ID派发前无连接、
302拒绝重放、截断。严格所有权12模块418函数64结构。
根包VM/Native各5/5及本地20/20，外部调用私有fetch编译拒绝。
根API48/21审阅，子包8/8全部双语审阅，确定性生成通过。
未访问真实Spark集群或凭据，21MiB测试临时输出已清理。
公开同源冷安装验收：Spark根/HTTPS子包同一cc9e6325，HTTP根/HTTPS
子包同一10438542；四条v3锁严格检查，锁字节不变。已安装子包的8项
来源精确API与独立源码一致，全部双语审阅及确定性生成。未重复原生执行，
独立缓存已清理。

当前官方目标为 CWANG=0 内置验证提供者，无用户外部TLS库或C工具链。测试驱动默认0，拒绝外部档案变量，独立锁缓存、仅允许Git用于锁定源码校验的PATH与干净HOME构建（无外部C编译器/工具链），实际子进程仅CWANG=0及空PATH；不自动回退。明确选择1及审核档案仅用于历史过渡兼容，不计入官方验收。上述原生TLS实测为历史外部提供者结果，stock0实际回执待独立验证。
默认可选独立验收使用明确哈希的预构建Linux amd64 peer；缺失即报告不可用，不隐式编译。维护者可显式选择WANG_GATE_PREPARE_PEER=1准备独立测试peer，无Go依赖下载。
用户允许外部 Git 处理包获取及锁定源码校验；编译与运行不得依赖外部C工具链或档案。实际子进程仍空PATH。

## stock0 编译器内置提供器实际收据

根和 HTTPS 子包精确 `846843be5ecd5c5242ba3dd5083babd7e75cc4d5`，HTTP 根和 HTTPS 子包 `10438542735efc1cada32c6839fe6da36e35032d`，v3 四行，锁哈希不变。Wang 1.0.10 编译器 SHA256 `f7ccb9242241c86021b59973947b904c161ef6453d13c1d9850f3309998db9c6`，公共核心8b3b3140；干净 HOME、仅 Git 源码托管 PATH、严格 12/424/64 模块/函数/结构、无外部 TLS archive/C 编译器/SDK。实际 Linux amd64 静态 ELF `cc588b8ed386a24f3f4d70f8d62719e1668df7657b07d40df8ca20c2292c56b6`。**19/19 HTTPS 只读监控，错误身份、过大列表、重复 JSON、错误 CA/名称/范围/标识、重定向及截断拒绝**。物理 AArch64 Kiri 上缓存 amd64 guest、1 CPU/256MiB、network-none，合成临时目录及容器已清理。不推断物理 x64 性能、真实集群/云凭证、其他目标或 VM/WBC TLS。独立测试工具不是应用依赖，复现见英文 README。

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
