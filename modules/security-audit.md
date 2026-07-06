# Security Audit 安全审计 v3.0 — Kali 渗透测试引擎

来源: Anthropic-Cybersecurity-Skills (Trending #12, 周增 25.8k Stars)
+ **kali-pentest v10.0** (★GitHub) — 269个Kali工具·AI自主渗透

---

## 核心架构：四层渗透测试体系

```
Layer 1: 审计原则 — 授权确认/执行标准/错误处理
Layer 2: 场景剧本 — 16个渗透场景(Web/AD/云/无线/移动等)
Layer 3: 工具目录 — 14类269个Kali CLI工具
Layer 4: 工具参考 — 每个工具的参数/命令示例/注意事项
```

---

## 使用方式

### 前提条件

需要一个可访问的Kali Linux环境，支持三种模式：

```
1. 本地模式: Agent直接在Kali主机上运行
2. SSH模式: 通过SSH连接远程Kali服务器
3. Docker模式: 连接到Kali Docker容器

用户说"我有Kali" / "Kali已就绪" → 进入渗透模式
用户说"没有Kali" → 走标准安全审计流程（仅静态分析）
```

### 渗透测试执行流程

```
用户说"渗透测试/安全审计/黑盒测试" + 提供目标
  │
  ├─ Step 0: 授权确认（必须！）
  │     "你是否拥有对目标进行渗透测试的书面授权？"
  │     用户确认 → 继续
  │     用户否认 → 拒绝执行
  │
  ├─ Step 1: 信息收集
  │     工具: nmap / masscan / dnsrecon / subfinder
  │     产出: 资产清单 + 开放端口 + 服务版本
  │
  ├─ Step 2: 漏洞扫描
  │     工具: nuclei / nikto / openssl / whatweb
  │     产出: 漏洞列表 + CVSS评分
  │
  ├─ Step 3: 漏洞验证（关键区别——不只是扫，要验证）
  │     工具: sqlmap / metasploit / hydra / burpsuite
  │     产出: 可被利用的漏洞证据
  │
  ├─ Step 4: 后渗透（横向移动/提权）
  │     工具: bloodhound / mimikatz / impacket
  │     产出: 影响范围评估 + 攻击链
  │
  └─ Step 5: 报告生成
       模板: CVSS评分 + 证据截图 + 修复建议
```

### 风险控制

```
高风险操作（数据导出/横向移动/提权）→ 必须用户确认后再执行

高风险操作列表:
  ├─ 数据导出/download: 确认
  ├─ 横向移动/pivot: 确认
  ├─ 提权/escalate: 确认  
  ├─ 暴力破解/bruteforce: 确认
  └─ 漏洞利用/exploit: 确认

低风险操作（扫描/信息收集/枚举）→ 自动执行，无需确认
```

---

## 16个渗透场景剧本

| 场景 | 目标 | 关键工具 |
|------|------|---------|
| Web应用 | SQL注入/XSS/SSRF | sqlmap/nikto/burpsuite |
| Active Directory | 域提权/横向移动 | bloodhound/impacket |
| 云原生(AWS/Azure/GCP) | IAM配置错误/存储桶泄露 | scoutsuite/pacu |
| 容器安全 | 逃逸/镜像漏洞 | trivy/docker-bench |
| API安全 | 认证绕过/注入 | kiterunner/jwt_tool |
| 无线网络 | WPA破解/Evil Twin | aircrack-ng/hcxdumptool |
| 移动应用 | 反编译/API分析 | apktool/mobsf |
| 工控/ICS | Modbus/SCADA分析 | modbus-cli/nmap脚本 |
| ...共16个 | 每个含完整攻击链 | 269个工具覆盖 |

---

## 双重模式：有Kali vs 无Kali

| 能力 | 标准审计（无Kali） | 渗透测试（有Kali） |
|------|-----------------|-----------------|
| 代码静态分析 | ✅ SAST扫描 | ✅ SAST扫描 |
| 依赖漏洞检查 | ✅ SCA | ✅ SCA |
| 密钥泄露扫描 | ✅ | ✅ |
| 端口扫描 | ❌ | ✅ nmap/masscan |
| 漏洞验证 | ❌ 只能推测 | ✅ sqlmap/metasploit |
| 后渗透 | ❌ | ✅ bloodhound/mimikatz |
| 攻击链证明 | ❌ 只能报告 | ✅ 端到端攻击链 |
| 绕过WAF | ❌ | ✅ 多种绕过技术 |
| 零日验证 | ❌ | ✅ fuzzing/逆向 |

---

## 与 OpenGod 其他模块协同

| 模块 | 协同方式 |
|------|---------|
| intelligence.md | 渗透情报收集（目标信息/子域名/泄露数据） |
| subagent-dev.md | 子代理并行扫描（一台扫Web、一台扫网络）|
| content-factory.md | 自动生成渗透测试报告 |
| self-healing.md | 工具调用失败时自动换参数重试 |
| token-economy.md | 扫描结果默认压缩输出 |

---

_版本: v3.0 (2026-07-06) — 融合 kali-pentest 269工具+16剧本，从静态审计升级为动态渗透_
