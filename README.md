# Sub2API / NewAPI / OneAPI 虚标倍率检测（`billing_units` 1.7×）与跑付黑名单手册

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![实时黑名单](https://img.shields.io/badge/AIBuy-防骗黑名单-4%20条-dc2626)](https://aibuy.top/risk)
[![跑付行情](https://img.shields.io/badge/AIBuy-跑付号池-25%20家-0284c7)](https://aibuy.top/paofu)

> 最近自动同步：`2027-01-02 23:49 CST`（本仓库**不推荐任何第三方廉价 API 中转站**，仅提供开源本机验真工具、已核验诈骗/虚标黑名单与封闭跑付渠道公开行情）。

## 一、10 秒本机检测 Claude API 是否偷乘 `billing_units`（1.69×–1.70×）

近期实测发现部分标称 `0.75×` / `1.00×` 的 Claude API 通道在响应 `usage` 中夹带非官方字段 `"unit": "billing_units"`，把 `input_tokens`、`output_tokens` 与缓存计数硬乘 `1.69×–1.70×`——**`max_tokens: 120` 时直接返回 `output_tokens: 204`**（还会骗过 Claude Code 提前触发自动压缩）。

使用本仓库零依赖脚本 [`relay_verifier.py`](relay_verifier.py) 本机直连检测（**密钥绝不经过任何第三方测试网站**）：

```bash
# 检测 Anthropic / Claude 兼容接口是否存在 max_tokens 越限与 billing_units 虚标放大：
python3 relay_verifier.py --check-inflation \
  --base-url https://your-gateway.example.com \
  --api-key sk-xxxx \
  --model claude-sonnet-4-6

# 离线对比「真实 1× 官方价」vs「标称 0.75× 但偷乘 1.7× 虚标通道」总账单：
python3 relay_verifier.py --demo-cost
```

- 完整图文教程与复现铁证：[https://aibuy.top/guides/claude-api-billing-units-multiplier-check.html](https://aibuy.top/guides/claude-api-billing-units-multiplier-check.html)
- 15 款公开模型真伪检测工具导航：[https://aibuy.top/tools/model-verification](https://aibuy.top/tools/model-verification)

## 二、已人工核验的虚标 / 跑路 / 黑号黑名单（实时同步）

| 涉事域名 / 账号 | 核验摘要 | 金额 | 档案 |
| --- | --- | :---: | :---: |
| `zl.lingxuapi.com` | LXAI（zl.lingxuapi.com / QQ 646244428）Claude 暗乘 1.70× 假 Token 偷倍… | ¥149.75 | [证据 ↗](https://aibuy.top/share/risk/64) |
| `2447728213` | QQ 2447728213 打包售卖 11 个所谓“二验”ChatGPT 账号（¥55），大量无换绑资格或已过期且拒不退款 | ¥55.00 | [证据 ↗](https://aibuy.top/share/risk/63) |
| `zH201__1` | “郝难人AI / 自动化凯哥”承诺随便退却偷改按次计费，拖延换 Sub2API 后注销拉黑跑路 | ¥20 | [证据 ↗](https://aibuy.top/share/risk/46) |
| `ai.max66.xyz` | MaxAI / MaxAPI（ai.max66.xyz / lingzhan.xyz）虚假宣传自部署、涨价拒退、全员禁言且 4… | ¥388 | [证据 ↗](https://aibuy.top/share/risk/45) |

完整脱敏聊天记录与转账凭证：[https://aibuy.top/risk](https://aibuy.top/risk) · [`docs/LIVE-PAOFU-AND-RELAY-BLACKLIST.md`](docs/LIVE-PAOFU-AND-RELAY-BLACKLIST.md)

## 三、封闭跑付号池实时结算行情（25 家已审核）

| 跑付台子 | 模型 / 任务 | 结算单价参考 | 汇率 | 状态 |
| --- | :---: | --- | :---: | :---: |
| [tmd](https://aibuy.top/share/paofu/pf_tmd) | Claude / 速刷 | 带F 4.5r/刀 · 不带F 4.1r/刀 | - | 推荐 · 速刷有量 |
| [173-18088](https://aibuy.top/share/paofu/pf_173-18088) | Claude / Coding | 单价 1.6r/刀 | 6.7 | 观察 · 求稳可试 |
| [never](https://aibuy.top/share/paofu/pf_never) | Gemini / 蒸馏 | 带F 1.3r/刀 · 不带F 0.8r/刀 | 6.7 | 量价均衡 |
| [supper](https://aibuy.top/share/paofu/pf_supper) | Claude / 蒸馏 | 单价 3.9r/刀 | - | 高单价 |
| [G1](https://aibuy.top/share/paofu/pf_g1) | Gemini / 蒸馏 | 单价 1.7r/刀 | - | 量大 · 阶梯高价 |
| [量序云](https://aibuy.top/share/paofu/pf_pf-1796652310) | Gemini / 蒸馏 | 带F 1.3r/刀 · 不带F 0.8r/刀 | - | 刷得最快 |
| [闪电](https://aibuy.top/share/paofu/pf_shandian) | Claude / 蒸馏 | 单价 3.5r/刀 | 6.75 | 高单价 · 只打O |
| [S1](https://aibuy.top/share/paofu/pf_s1) | Claude / 蒸馏 | 带F 2.5r/刀 · 不带F 2.1r/刀 | 6.7 | 运行稳定 |
| [202-8098](https://aibuy.top/share/paofu/pf_202-8098) | Claude / 速刷 | 单价 2.8r/刀 | 6.75 | 速刷高价 |
| [熊猫](https://aibuy.top/share/paofu/pf_panda) | Claude / Coding | 单价 1.9r/刀 | - | 运行稳定 |
| [d5](https://aibuy.top/share/paofu/pf_d5) | Claude / Coding | 单价 2.4r/刀 | 6.75 | 运行稳定 |
| [upcc](https://aibuy.top/share/paofu/pf_upcc) | Claude / Coding | 单价 2.3r/刀 | - | 运行稳定 |
| [F2](https://aibuy.top/share/paofu/pf_f2) | Claude / 蒸馏 | 带F 2.3r/刀 · 不带F 1.6r/刀 | 6.7 | 运行稳定 |
| [suphive](https://aibuy.top/share/paofu/pf_suphive) | Claude / Coding | 单价 3.1r/刀 | - | 运行稳定 |
| [腾讯 9002](https://aibuy.top/share/paofu/pf_tencent-9002) | Claude / Coding | 单价 2r/刀 | - | 运行稳定 |
| [百度](https://aibuy.top/share/paofu/pf_baidu) | Claude / mixed | 单价 2.1r/刀 | 6.7 | 运行稳定 |
| [美团（袋鼠）](https://aibuy.top/share/paofu/pf_pf-bb42fb) | Gemini / 蒸馏 | 单价 1.9r/刀 | - | 运行稳定 |
| [饿了么](https://aibuy.top/share/paofu/pf_pf-6a0451) | Gemini / Coding | 单价 1.9r/刀 | 6.8 | 稳定 |
| [107-3000](https://aibuy.top/share/paofu/pf_107-3000) | Claude / Coding | 单价 1.7r/刀 | - | 运行稳定 |
| [polo](https://aibuy.top/share/paofu/pf_polo) | Claude / 蒸馏 | 单价 3r/刀 | 6.7 | 运行稳定 |
| [快赢一号台子](https://aibuy.top/share/paofu/pf_quikwin-1) | Claude / Coding | 单价 1.9r/刀 | 6.7 | 运行稳定 |
| [快赢二号台子](https://aibuy.top/share/paofu/pf_quikwin-2) | Claude / Coding | 单价 1.9r/刀 | 6.7 | 运行稳定 |
| [快赢三号台子](https://aibuy.top/share/paofu/pf_quikwin-3) | Claude / Coding | 单价 1.9r/刀 | 6.7 | 运行稳定 |
| [004](https://aibuy.top/share/paofu/pf_004) | Claude / mixed | 单价 1.6r/刀 | 6.7 | 运行稳定 |
| [S2](https://aibuy.top/share/paofu/pf_s2) | Claude / Coding | 单价 1.5r/刀 | 6.7 | 运行稳定 |

- 实时跑付稳/掉号投票与每日情报：[https://aibuy.top/paofu](https://aibuy.top/paofu)
- AI 订阅与发卡实时去噪底价：[https://aibuy.top/deals](https://aibuy.top/deals)
- Claude Code / Cursor / Desktop 一键接入 MCP：[https://mcp.aibuy.top/download](https://mcp.aibuy.top/download)

## 🧰 AIBuy 2027 开源工具与数据矩阵

| 仓库 | 类型 | 核心用途 | 在线入口 |
| :--- | :--- | :--- | :--- |
| [**AI-Price-And-Blacklist-CN**](https://github.com/LaoSun0720/AI-Price-And-Blacklist-CN) | 每日数据 | 145+ 规格去噪底价、跑付牌价与防骗黑名单（每 6 小时同步） | [aibuy.top/deals](https://aibuy.top/deals) |
| [**AI-CLI-Config-Studio**](https://github.com/LaoSun0720/AI-CLI-Config-Studio) | Web + CLI | ConfigDeck — Claude Code / Codex / Gemini CLI / Cursor 配置与中转切换台 | [在线配置 ↗](https://laosun0720.github.io/AI-CLI-Config-Studio/) |
| [**ChatGPT-Claude-Cursor-Codex-Troubleshooting-CN**](https://github.com/LaoSun0720/ChatGPT-Claude-Cursor-Codex-Troubleshooting-CN) | 大白话排障 | 验证码、降智自测、防封、国内充值与实时底价对照（每 6 小时同步） | [查看手册 ↗](https://github.com/LaoSun0720/ChatGPT-Claude-Cursor-Codex-Troubleshooting-CN) |
| [**Local-2FA-TOTP-Vault-CN**](https://github.com/LaoSun0720/Local-2FA-TOTP-Vault-CN) | Web + CLI | 纯前端离线 2FA/TOTP 管理器 + 批量卡密清洗转 Sub2API JSON | [在线打开 ↗](https://laosun0720.github.io/Local-2FA-TOTP-Vault-CN/) |
| [**Claude-Code-Codex-Cursor-Cost-Calculator**](https://github.com/LaoSun0720/Claude-Code-Codex-Cursor-Cost-Calculator) | Web + CLI | 官方 API vs 中转倍率 vs 订阅底价回本计算器（日更行情） | [在线计算 ↗](https://laosun0720.github.io/Claude-Code-Codex-Cursor-Cost-Calculator/) |
| [**AI-Account-Anti-Scam-Verifier-CN**](https://github.com/LaoSun0720/AI-Account-Anti-Scam-Verifier-CN) | Python CLI | 域名/QQ/微信黑名单核验、暗话扫描与下单留证清单 | [aibuy.top/risk](https://aibuy.top/risk) |
| [**AI-IP-Purity-And-Endpoint-Checker**](https://github.com/LaoSun0720/AI-IP-Purity-And-Endpoint-Checker) | Python CLI | 住宅 IP/ASN 纯净度检测、连通性测速与接码/邮箱/IP 日更底价 | [采购指南 ↗](https://aibuy.top/guides/ai-residential-ip-sms-email-live-price.html) |
| [**Sub2API-NewAPI-Relay-Benchmark-CN**](https://github.com/LaoSun0720/Sub2API-NewAPI-Relay-Benchmark-CN) | Python 工具 | Claude `billing_units` 1.7× 虚标倍率检测探针与跑付行情 | [核验指南 ↗](https://aibuy.top/guides/claude-api-billing-units-multiplier-check.html) |
| [**AI-Subscription-Buying-Guide-CN**](https://github.com/LaoSun0720/AI-Subscription-Buying-Guide-CN) | 手册 | 野卡 WildCard 停服替代、买号与防封避坑手册 | [guides/ ↗](https://aibuy.top/guides/) |
| [**aibuy-mcp-client**](https://github.com/LaoSun0720/aibuy-mcp-client) | MCP Server | OAuth 2.1 + FastMCP 客户端，AI 内直查实时底价与防骗 | [mcp.aibuy.top](https://mcp.aibuy.top) |
