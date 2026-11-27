# customer-intel-digest (Customer Intel Digest)

> **WorkBuddy Skill**：面向 B2B 销售、BD 与售前团队的客户行业动态与项目情报自动抓取摘要技能。
> **WorkBuddy Skill**: Automated B2B customer intelligence, tender/bid monitoring, and sales lead digest for sales, BD, and pre-sales teams.

[效果预览 / Output Showcase](#效果预览--output-showcase) | [中文文档](#中文文档) | [English Documentation](#english-documentation)

- **当前版本 / Version**：`v2.0.0`
- **作者 / Author**：Steven的能量场
- **协议 / License**：MIT License

---

<a id="效果预览--output-showcase"></a>
## ✨ 效果预览 / Output Showcase

一句话指令（如 `“生成今日所有监控客户的情报日报，并结合我方产品提炼商机”`），即可自动完成全网检索、日期核验、语义去重，并输出**可直接转发群聊的速览**与**结构化商机日报**：

### 1. 对话即时预警 & IM 群转发速览

```text
⚠️ 重大变化提醒：示例智造股份昨日预中标华东电网 1.86 亿元计量设备采购，二期车间同步封顶！

【客户情报速览｜2026-11-27】
监控 4 家，新增动态 2 家：
• 示例智造股份：预中标华东电网1.86亿+二期封顶 → 建议：下周携MES方案切入排产升级
• 示例能源装备：发1200万集控招标+竞品A已介入 → 建议：12/05前核对标书抢占技术分
（完整报告与原文链接已归档至 customer-intel-2026-11-27.md）
```

### 2. 日报核心模块示例（高优告警 · 对比总览 · 商机映射）

> **报告日期**：2026-11-27 ｜ **覆盖窗口**：2026-11-26 至 2026-11-27 ｜ **监控客户**：共 4 家（本期有动态 2 家）

#### ⚠️ 今日重大变化
- 🔴 **示例智造股份**：公告成为华东电网 2026 年第二批智能计量设备招标第一中标候选人，预计中标金额 **1.86 亿元** —— 商机/影响：大额订单排产将显著拉动台州生产基地 MES 排程与质量追溯扩容需求（[来源](https://www.cninfo.com.cn/example-announcement-001)）
- 🔴 **[风险] 示例能源装备**：因某储能子项目工期延误收到地方能源监管局履约约谈通报（无行政处罚金额） —— 商机/影响：建议售前沟通时暂缓强推长周期改造，优先核实项目交付风险（[来源](https://www.gov.cn/example-notice-002)）

#### 三、客户动态横向对比总览（静默客户自动单行折叠）

| 客户名称 | 招投标/项目 | 经营/行业动态 | 竞品动作 | 最高等级 | 本期核心信号与商机一句话 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 示例智造股份 | 预中标 1.86 亿元 | 二期数字化车间封顶 | 无 | 🔴 高 | 大单落地+车间封顶双触发，立即推进 MES 选型 |
| 示例能源装备 | 发布 1,200 万招标 | 收到履约进度约谈通报 | 竞品 A 参与技术交流 | 🔴 [风险] | 12/05 前抢抓集控平台标书窗口，主打稳健交付 |
| *其余 2 家静默客户* | 无新增 | 无新增 | 无新增 | ⚪ 静默 | 持续常规监控 |

#### 四、可跟进商机线索清单
- [ ] **[高优｜示例智造股份]** 联系台州工厂 IT/制造中心负责人，结合昨日 1.86 亿大单交付压力与二期封顶节点，约下周三前做 MES 排产与追溯方案正式演示 —— **匹配方案**：`MES制造执行系统` + `设备预测性维护` ｜ **建议窗口**：下周内（2026-12-04 前）
- [ ] **[高优｜示例能源装备]** 下载集控中心二期招标文件核对技术评分项，重点针对竞品 A 方案准备高可用与按期交付对比材料 —— **匹配方案**：`工业互联网平台` ｜ **建议窗口**：2026-12-05 标书获取截止前

<details>
<summary>📄 点击展开查看完整样例报告全文（含执行摘要、分客户明细、[历史轨迹] / [内部纪要] 隔离及来源索引）</summary>

> 注：完整样例文件亦独立保存于 [examples/sample_report_2026-11-27.md](examples/sample_report_2026-11-27.md)（基于虚拟示例数据生成）。

### 一、执行摘要

1. **示例智造股份**：2026-11-26 预中标华东电网 **1.86 亿元** 计量设备采购项目，交付集中于明年 Q1-Q2 —— **商机切入**：结合我方 `MES制造执行系统` 与 `设备预测性维护` 方案，建议下周内对接生产制造中心，切入一季度扩产前的产线数字化防错与排程升级。
2. **示例能源装备**：同期发布集控中心二期招标公告（预算 **1,200 万元**），竞品 A 已出现在前期技术交流报道中 —— **商机切入**：需携我方 `工业互联网平台` 在 12 月 5 日标书获取截止前完成技术差异化对齐，并关注其近期履约通报带来的交付稳健性诉求。

### 二、分客户明细

#### 2.1 示例智造股份（电力设备 / 智能仪表 ｜ 优先级：高）
- **项目与招投标进展**：**[2026-11-26]** 华东电网营销项目 2026 年第二次物资招标采购中标候选人公示：浙江示例智能制造股份有限公司位列包 1 第一中标候选人，投标报价 **1.86 亿元**，交货期为 2027 年 1 月至 6 月（[来源](https://www.cninfo.com.cn/example-announcement-001)）
- **行业与经营动态**：**[2026-11-26]** 公司在投资者互动平台回复称，台州二期智能仪表数字化车间已完成主体封顶，预计明年 Q1 启动设备联调（[来源](https://www.cninfo.com.cn/example-qa-003)）
- **竞品动作**：暂无新增
- **关联背景（历史轨迹 / 内部纪要）**：
  - `[历史轨迹]` 2026-10-18 曾公告拟投入 8,500 万元用于台州智能电表产线自动化与信息化改造（[来源](https://www.cninfo.com.cn/example-history-101)）
  - `[内部纪要]` 11 月初售前与对方 IT 部做过 MES 架构初访，客户表示“等年底大单落地和车间封顶后再启动选型”

#### 2.2 示例能源装备（能源电力 / 新能源储能 ｜ 优先级：中）
- **项目与招投标进展**：**[2026-11-27]** 发布《某省新能源储能电站集控中心二期软件平台公开招标公告》，预算 **1,200 万元**，报名及标书获取截止 **2026-12-05 17:00**（[来源](https://www.ccgp.gov.cn/example-tender-004)）
- **行业与经营动态**：**[2026-11-26]** 地方能源监管部门发布月度工程建设通报，提示示例能源装备下属某储能场站并网验收进度滞后，已要求提交整改排期（[来源](https://www.gov.cn/example-notice-002)）
- **竞品动作**：**[2026-11-26]** 某竞品 A 官方公众号发文称已受邀参加示例能源装备“智慧储能运维研讨会”并展示其集控底座方案（[来源](https://mp.weixin.qq.com/s/example-competitor-005)）
- **关联背景（历史轨迹 / 内部纪要）**：
  - `[历史轨迹]` 2026-09-12 曾完成省属 3 个独立储能电站一期并网投运

> 📭 **本期无新增公开动态客户（2 家）**：示例新材料、示例精密机电

### 五、原始来源核验索引

1. [华东电网 2026 年第二次物资招标中标候选人公示（示例）](https://www.cninfo.com.cn/example-announcement-001)（发布日期：2026-11-26）
2. [地方能源监管月度工程建设通报（示例）](https://www.gov.cn/example-notice-002)（发布日期：2026-11-26）
3. [示例智造股份投资者互动平台问答（示例）](https://www.cninfo.com.cn/example-qa-003)（发布日期：2026-11-26）
4. [某省新能源储能电站集控中心二期公开招标公告（示例）](https://www.ccgp.gov.cn/example-tender-004)（发布日期：2026-11-27）
5. [竞品 A 参加智慧储能运维研讨会动态（示例）](https://mp.weixin.qq.com/s/example-competitor-005)（发布日期：2026-11-26）

</details>

---

<a id="中文文档"></a>
## 中文文档

**客户行业动态与项目信息自动抓取摘要（Customer Intel Digest）** 支持通过自然语言对话快速配置监控客户与我方产品画像，自动从公开网络、企业官网/公众号及可选内部知识库抓取客户招投标、签约融资、高管变动与竞品动作，经过日期强核验与语义增量去重后，产出结构化日报/周报。

### 核心特性（v2.0.0）

1. **零脚本全平台开箱即用**：纯 Markdown 工作流 + 结构化语义键（`dedupe_key` + `clean_url`）增量去重，不依赖本地 Python/Shell 环境，Windows/macOS 与每日定时自动化均可无额外权限弹窗稳定运行。
2. **代码与用户数据物理隔离**：所有持久化配置、去重记录与客户历史画像统一存放在 `~/.workbuddy/data/customer-intel-digest/`，技能安装目录保持纯净只读，后续技能升级不丢客户数据、不阻塞市场自动更新。
3. **跨强弱模型稳态设计**：
   - 将原版 13 个碎片文件高内聚收敛为 6 个核心文件，降低多跳上下文损耗；
   - 采用**每客户 3–4 条布尔分桶检索**与全称/简称双轨匹配（内置非布尔搜索工具降级兜底）；
   - 强化发布日期硬核验、国内标讯平台登录墙绕行、`[历史轨迹]` 与 `[内部纪要]` 标签严格隔离，并内置正反例写作标杆与“宁缺毋滥”防幻觉铁律。
4. **可落地的商机映射与静默折叠**：通过 `our_context.offerings` 将客户招标/扩产信号直接映射到我方对应方案；当日无动态客户自动单行折叠，告别满屏 `- 无` 噪音。

### 仓库结构

```text
WorkBuddy-skill-customer-intel-digest/
├── customer-intel-digest/                # WorkBuddy 技能核心包（打包上传对象）
│   ├── SKILL.md                          # 技能主定义（市场元数据、6步流程、跨模型护栏、Gotchas）
│   ├── assets/
│   │   └── report_template.md            # 日报/周报结构模板（含静默客户折叠与正反例标杆）
│   └── references/
│       ├── customers.example.json        # v2 客户与我方业务画像模板
│       ├── onboarding_and_schema.md      # 引导式配置向导与 Schema 字段规范
│       ├── search_playbook.md            # 布尔分桶检索词库与国内信源红黑榜
│       └── state_and_profiles.md         # 无脚本结构化语义去重与客户历史画像规范
├── examples/
│   └── sample_report_2026-11-27.md       # 完整日报输出效果样例
├── tools/
│   └── package_and_verify.py             # 自动化结构校验与纯净 zip 打包脚本
├── LICENSE
└── README.md
```

### 快速上手

#### 方式一：本地打包后导入 WorkBuddy

1. 克隆本仓库并运行校验打包脚本：
   ```bash
   python3 tools/package_and_verify.py
   ```
2. 在 WorkBuddy 中点击 **添加技能（Add Skill）→ 上传技能（Upload Skill）**，选择生成的 `dist/customer-intel-digest-v2.0.0.zip`（或直接选择 `customer-intel-digest/` 文件夹）。

#### 方式二：常用对话指令示例

- **引导配置客户**：“帮我添加监控客户：万胜智能，重点关注招投标和扩产动态”
- **配置我方产品**：“更新一下我们的主营产品信息：MES制造执行系统、设备预测性维护”
- **生成每日情报**：“生成今日所有监控客户的情报日报，并结合我方产品提炼商机”
- **临时追踪单客户**：“追踪某省能源集团最近7天的招标公告和竞品动作”

---

<a id="english-documentation"></a>
## English Documentation

**Customer Intel Digest** (`customer-intel-digest`) is a **WorkBuddy Skill** built for B2B sales, business development (BD), and pre-sales teams. Through natural conversation, users can configure a customer watchlist alongside their own product offerings. The skill aggregates tenders/bids, partnerships, funding, executive changes, and competitor moves from public web sources, official channels, and optional internal knowledge bases—applying strict publication-date verification and semantic deduplication to deliver actionable daily/weekly Markdown digests and ready-to-share IM group summaries.

- **Full Sample Report**: [examples/sample_report_2026-11-27.md](examples/sample_report_2026-11-27.md)

### Key Features (v2.0.0)

1. **Zero-Dependency, Cross-Platform Reliability**: Runs purely via Markdown instructions and native file tools using canonical semantic dedupe keys (`dedupe_key` + `clean_url`). Requires no local Python/Shell runtime, avoiding extra execution prompts on Windows/macOS and unattended scheduled tasks.
2. **Strict Separation of Skill Code & Runtime Data**: User configurations, dedupe history, and customer profiles are stored exclusively under `~/.workbuddy/data/customer-intel-digest/`, keeping the installed skill package read-only so marketplace upgrades never overwrite user data.
3. **Cross-Model Robustness (Strong & Fast/Lightweight LLMs)**:
   - Consolidates 13 fragmented files into 6 cohesive files to minimize multi-hop context loss;
   - Uses **3–4 Boolean bucket queries per customer** (with full-name/alias dual matching and plain-keyword fallbacks);
   - Enforces publication-date verification, paywall/login-wall bypass playbooks, strict badge isolation (`[历史轨迹]` vs. `[内部纪要]`), contrastive few-shot benchmarks, and a strict zero-fabrication guardrail.
4. **Actionable Lead Mapping & Noise Reduction**: Maps customer events directly to your `our_context.offerings`, folds inactive customers into a single summary line, and generates an IM-ready digest snippet.

### Repository Layout

```text
WorkBuddy-skill-customer-intel-digest/
├── customer-intel-digest/                # Core WorkBuddy skill package (upload target)
│   ├── SKILL.md                          # Main skill spec (metadata, 6-step workflow, guardrails, gotchas)
│   ├── assets/
│   │   └── report_template.md            # Digest template (quiet-customer folding & quality benchmarks)
│   └── references/
│       ├── customers.example.json        # v2 customer & offering configuration template
│       ├── onboarding_and_schema.md      # Guided onboarding wizard & JSON schema
│       ├── search_playbook.md            # Boolean bucket search playbook & source tier list
│       └── state_and_profiles.md         # Scriptless semantic dedupe & historical profile spec
├── examples/
│   └── sample_report_2026-11-27.md       # End-to-end sample digest output
├── tools/
│   └── package_and_verify.py             # Automated validator & marketplace ZIP builder
├── LICENSE
└── README.md
```

### Quick Start

#### 1. Validate & Package Locally

```bash
python3 tools/package_and_verify.py
```

Upload the generated `dist/customer-intel-digest-v2.0.0.zip` (or import the `customer-intel-digest/` folder directly) via WorkBuddy **Add Skill → Upload Skill**.

#### 2. Example Prompts

- **Onboard a customer**: `"Add customer Wansheng Smart to my watchlist, focusing on tenders and expansion news"`
- **Generate daily digest**: `"Generate today's customer intelligence digest and highlight actionable sales leads"`
- **Ad-hoc 7-day check**: `"Track bidding announcements and competitor moves for Provincial Energy Group over the past 7 days"`
