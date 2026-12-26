# Sub2API / NewAPI / OneAPI 上游选台、账单对账与模型验真手册

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![实时跑付行情](https://img.shields.io/badge/AIBuy-24家跑付渠道实时行情-0284c7)](https://aibuy.top/?view=paofu)
[![模型验真导航](https://img.shields.io/badge/AIBuy-15款模型真伪检测工具-16a34a)](https://aibuy.top/?view=tools&category=model-verification)

面向自建 **Sub2API / NewAPI / OneAPI** 网关站长、**Claude Code / Cursor / Codex** 重度开发者与企业 API 采购人员的开源实操仓库：

1. **零依赖本机核验脚本 [`relay_verifier.py`](relay_verifier.py)**：纯 Python 标准库编写，无需把生产 API Key 提交给陌生第三方测试网站，直接在本机完成结构化遵循测试、延迟采样，以及「输入 + 输出 + Prompt Cache 读写 + 失败重试损耗」真实综合成本对比。
2. **11 篇深度对账与防扣量指南（[`docs/`](docs/)）**：涵盖中转站低倍率拆解、5 组可复现模型盲测题、Claude Code 缓存账单核算、DeepSeek R1/V3 首字延迟（TTFT）与吞吐评测、封闭跑付台子邀请准入与结算账本核验。
3. **实时公开数据源联动**：
   - 跑付台子 / 上游渠道实时挂牌汇率与稳/掉号社区反馈：https://aibuy.top/?view=paofu
   - API / Token / 算力源头供需对接看板：https://aibuy.top/?view=matching
   - 15 款公开模型真伪与降智检测工具导航：https://aibuy.top/?view=tools&category=model-verification
   - 历史跑路中转站与高危收款主体黑名单查询：https://aibuy.top/?view=risk
   - 在 Claude Code / Cursor 内通过 MCP 直接查行情：https://github.com/LaoSun0720/aibuy-mcp-client

---

## 一、快速运行本机对账与接口核验工具

无需安装任何第三方依赖（Python 3.10+ 即可）：

```bash
# 1. 运行双渠道「输入/输出/缓存读写/失败重试」真实成本对比演示（纯离线计算）：
python3 relay_verifier.py --demo-cost

# 2. 对指定 OpenAI 兼容网关（NewAPI / OneAPI / Sub2API）做本机探针（密钥仅发往你指定的 base-url）：
python3 relay_verifier.py \
  --base-url https://your-gateway.example.com/v1 \
  --api-key sk-xxxx \
  --model claude-sonnet-4-20250514 \
  --runs 3
```

---

## 二、API 网关对账、模型盲测与跑付选台专题目录

| 编号 | 专题指南 | 仓库 Markdown | 在线排版阅读（含结构化 FAQ） |
| :---: | :--- | :---: | :---: |
| 09 | API 中转站的低倍率怎么算账？把输入、输出、缓存和重试拆开看 | [阅读](docs/09-api-billing-multiplier.md) | [网页版 ↗](https://aibuy.top/guides/09-api-billing-multiplier.html) |
| 10 | 怀疑 API 中转换了模型？五组可复现盲测题与十五款公开验真工具 | [阅读](docs/10-model-blind-tests.md) | [网页版 ↗](https://aibuy.top/guides/10-model-blind-tests.html) |
| 11 | Claude Code 的缓存到底省了多少？从一次代码审查算到整周 API 账单 | [阅读](docs/11-claude-code-cache-cost.md) | [网页版 ↗](https://aibuy.top/guides/11-claude-code-cache-cost.html) |
| 12 | DeepSeek 官方 API、云厂商托管与第三方渠道怎么选？拆开测首字延迟和吞吐量 | [阅读](docs/12-deepseek-ttft-throughput.md) | [网页版 ↗](https://aibuy.top/guides/12-deepseek-ttft-throughput.html) |
| 13 | OpenAI API 转接、网页会话转接与混合资源池，企业数据会经过谁？ | [阅读](docs/13-openai-api-data-boundaries.md) | [网页版 ↗](https://aibuy.top/guides/13-openai-api-data-boundaries.html) |
| 14 | NewAPI、OneAPI 自用网关接好以后，怎样验收上游稳定性和账单 | [阅读](docs/14-gateway-reconciliation.md) | [网页版 ↗](https://aibuy.top/guides/14-gateway-reconciliation.html) |
| 15 | 模型测试站要求填写 API Key，能给吗？开发者提交前检查与泄露处置清单 | [阅读](docs/15-api-key-test-safety.md) | [网页版 ↗](https://aibuy.top/guides/15-api-key-test-safety.html) |
| 16 | 企业采购 AI API，报价方、收款方、履约方、退款方怎样逐一核验？ | [阅读](docs/16-enterprise-api-procurement.md) | [网页版 ↗](https://aibuy.top/guides/16-enterprise-api-procurement.html) |
| 18 | 上游 AI 渠道为什么不开放注册，邀请准入和结算账期怎么核对 | [阅读](docs/18-channel-admission.md) | [网页版 ↗](https://aibuy.top/guides/18-channel-admission.html) |
| 19 | AI 算力与订阅资源的结算账本，单价、有效计量与中断损耗怎么算 | [阅读](docs/19-settlement-ledger.md) | [网页版 ↗](https://aibuy.top/guides/19-settlement-ledger.html) |
| 20 | 微信群和 Telegram 群询价为什么越问越贵，附 AI 供需看板询价模板 | [阅读](docs/20-structured-inquiry.md) | [网页版 ↗](https://aibuy.top/guides/20-structured-inquiry.html) |
| 特辑 | 搭完 Sub2API / NewAPI 后去哪找稳定跑付渠道？牌价与流速净收益测算 | — | [网页版 ↗](https://aibuy.top/guides/sub2api-newapi-paofu-channels.html) |
| 特辑 | 跑付台子官网为什么没有注册入口？一级代理开户与结算防扣量清单 | — | [网页版 ↗](https://aibuy.top/guides/paofu-account-opening.html) |

---

## 三、关联开源数据与工具仓库

- **每 6 小时自动同步 AI 订阅去噪底价 + 跑付行情 + 防骗黑名单总库**：https://github.com/LaoSun0720/AI-Price-And-Blacklist-CN
- **AIBuy 官方 MCP Server & 客户端工具包（75 个远程 OAuth 2.1 工具 + 本地免登录 `FastMCP`）**：https://github.com/LaoSun0720/aibuy-mcp-client
- **2026 中文 AI 订阅买号/代充避坑与野卡停服替代手册**：https://github.com/LaoSun0720/AI-Subscription-Buying-Guide-CN
- **全部 27 篇静态采购与风控指南总目录**：https://aibuy.top/guides/
