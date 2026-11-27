# customer-intel-digest (Customer Intel Digest)

[中文文档](#中文文档) | [English Documentation](#english-documentation)

---

<a id="中文文档"></a>
## 中文文档

**客户行业动态与项目信息自动抓取摘要（Customer Intel Digest）** 是一款面向 B2B 销售、BD 与售前团队的 **WorkBuddy Skill**。它支持通过对话快速配置监控客户与我方产品画像，自动从公开网络、企业官网/公众号及可选内部知识库抓取客户招投标、签约融资、高管变动与竞品动作，经过日期强核验与语义增量去重后，产出结合我方产品商机的结构化日报/周报及 IM 群转发速览。

- **当前版本**：`v2.0.0`
- **作者**：Steven的能量场
- **开源协议**：MIT License
- **输出样例**：查看完整日报效果样例 → [examples/sample_report_2026-11-27.md](examples/sample_report_2026-11-27.md)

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
2. 在 WorkBuddy 中点击 **添加技能（Add Skill）→ 上传技能（Upload Skill）**，选择生成的 `dist/customer-intel-digest.zip`（或直接选择 `customer-intel-digest/` 文件夹）。

#### 方式二：常用对话指令示例

- **引导配置客户**：“帮我添加监控客户：万胜智能，重点关注招投标和扩产动态”
- **配置我方产品**：“更新一下我们的主营产品信息：MES制造执行系统、设备预测性维护”
- **生成每日情报**：“生成今日所有监控客户的情报日报，并结合我方产品提炼商机”
- **临时追踪单客户**：“追踪某省能源集团最近7天的招标公告和竞品动作”

---

<a id="english-documentation"></a>
## English Documentation

**Customer Intel Digest** (`customer-intel-digest`) is a **WorkBuddy Skill** built for B2B sales, business development (BD), and pre-sales teams. Through natural conversation, users can configure a customer watchlist alongside their own product offerings. The skill aggregates tenders/bids, partnerships, funding, executive changes, and competitor moves from public web sources, official channels, and optional internal knowledge bases—applying strict publication-date verification and semantic deduplication to deliver actionable daily/weekly Markdown digests and ready-to-share IM group summaries.

- **Version**: `v2.0.0`
- **Author**: Steven的能量场
- **License**: MIT License
- **Sample Output**: See a full example digest in [examples/sample_report_2026-11-27.md](examples/sample_report_2026-11-27.md)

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

Upload the generated `dist/customer-intel-digest.zip` (or import the `customer-intel-digest/` folder directly) via WorkBuddy **Add Skill → Upload Skill**.

#### 2. Example Prompts

- **Onboard a customer**: `"Add customer Wansheng Smart to my watchlist, focusing on tenders and expansion news"`
- **Generate daily digest**: `"Generate today's customer intelligence digest and highlight actionable sales leads"`
- **Ad-hoc 7-day check**: `"Track bidding announcements and competitor moves for Provincial Energy Group over the past 7 days"`
