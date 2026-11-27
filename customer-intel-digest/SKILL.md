---
name: customer-intel-digest
version: 2.0.0
author: "Steven的能量场"
display_name: 客户行业动态与项目信息自动抓取摘要
display_name_en: Customer Intel Digest
description: 自动抓取、核验并汇总目标客户的行业动态、招投标/项目进展与竞品动作，或管理监控客户名单。当用户要求监控/追踪某客户动态、生成客户情报日报或周报、查询中标/招标信息、监控竞品在目标客户处的动作、挖掘销售商机线索，或要求添加/查看/修改监控客户配置时使用。不适用于无特定目标客户的宏观行业白皮书撰写、内部纯销售财务报表统计、或通用网页爬虫脚本开发。
description_zh: 面向销售、BD与售前团队的客户情报自动化技能。支持对话式配置监控客户与我方产品画像，从公开网络、官网/公众号及可选内部知识库抓取客户招投标、签约融资、人事变动与竞品动作，经日期核验与增量去重后产出结构化日报/周报及IM群速览。
description_en: Automated B2B customer intelligence skill for sales, BD, and pre-sales teams. Supports guided customer watchlist and product offering setup, aggregates tenders/bids, partnerships, funding, executive changes, and competitor moves from web sources, official channels, and optional internal docs, applies date verification and deduplication, and delivers structured Markdown digests.
examples_zh:
  - "帮我添加监控客户：万胜智能，重点关注招投标和扩产动态"
  - "生成今日所有监控客户的情报日报，并结合我方产品提炼商机"
  - "追踪某省能源集团最近7天的招标公告和竞品动作"
  - "查看我当前监控了哪些客户，并配置我方的主营产品信息"
examples_en:
  - "Add customer Wansheng Smart to my watchlist, focusing on tenders and expansion news"
  - "Generate today's customer intelligence digest and highlight actionable sales leads"
  - "Track bidding announcements and competitor moves for Provincial Energy Group over the past 7 days"
  - "Show my current monitored customers and update our product offerings"
---

# 客户行业动态与项目信息自动抓取摘要（v2.0）

## 一、核心定位与数据路径铁律

本技能将分散的公开标讯、企业新闻、官网/公众号动态及团队内部背景，自动聚合为按客户维度组织、映射我方产品商机的结构化情报简报（日报/周报）。

### 全局固定存储路径（读写前必看）

为确保技能升级不丢失用户数据且跨工作区一致生效，所有持久化配置与运行时状态**唯一固定**存放在用户数据目录，而生成的报告文件保存在当前工作目录：

| 数据类型 | 固定路径 | 读写规则 |
| :--- | :--- | :--- |
| **客户与我方配置** | `~/.workbuddy/data/customer-intel-digest/customers.json` | 读取客户清单与 `our_context`；仅在配置向导中修改 |
| **增量去重记录** | `~/.workbuddy/data/customer-intel-digest/state/seen_items.json` | 每次运行读取比对，结束时整文件规范写回 |
| **客户历史画像** | `~/.workbuddy/data/customer-intel-digest/profiles/<客户名>.json` | 读取历史背景，有新事件时整文件更新写回 |
| **成品日报/周报** | `<当前工作目录>/customer-intel-YYYY-MM-DD.md`（周报为 `customer-intel-week-YYYY-WW.md`） | 若用户显式指定输出路径则按用户指定保存 |

> **路径禁令**：严禁向技能安装包目录（`~/.workbuddy/skills/customer-intel-digest/`）内写入任何用户配置或运行时状态文件；严禁直接拿技能包内的 `references/customers.example.json` 示例客户去执行联网抓取。

---

## 二、意图路由（第一步先判分支）

收到用户指令后，先按以下 3 条分支精准分流：

1. **分支 A · 配置管理意图**（用户说“添加/新增/修改/删除监控客户”“配置我方产品”“查看当前监控名单”）：
   - 按需读取 `@references/onboarding_and_schema.md`，执行引导式问答配置并写入 `~/.workbuddy/data/customer-intel-digest/customers.json`，完成后询问用户是否立即运行抓取。
2. **分支 B · 常规运行但尚未初始化配置**（用户说“生成今日客户日报”，未在对话中点名具体客户，且 `~/.workbuddy/data/customer-intel-digest/customers.json` 不存在或 `customers` 为空数组）：
   - 读取 `@references/onboarding_and_schema.md` 与 `@references/customers.example.json`，明确告知用户尚未配置监控客户，并发起首轮轻量问答（询问首个要监控的客户名称及我方主营产品），**绝对禁止用模板里的“示例集团”假数据执行搜索**。
3. **分支 C · 执行情报抓取与报告生成**（`customers.json` 已有真实客户，或用户在对话中直接点名了本次要抓取的客户名）：
   - 若用户在对话中临时指定客户（如“帮我查一下近7天宁德时代的招投标和动态”），以对话指令为准直接进入下方工作流（可读取全局 `customers.json` 中的 `our_context` 辅助分析商机，无需回写 `customers.json`）。
   - 严格按下方「三、标准 6 步工作流」顺序执行。

---

## 三、标准 6 步工作流

执行过程中请按步骤推进，不得跳步：

### 步骤 1：加载配置、历史状态与时间标尺

1. 读取 `~/.workbuddy/data/customer-intel-digest/customers.json`，提取 `our_context`（我方产品/方案、告警金额阈值 `alert_amount_threshold_wan`，未配置则默认 `500` 万元）与目标 `customers` 列表。
2. 读取 `~/.workbuddy/data/customer-intel-digest/state/seen_items.json`（文件不存在则在内存中视为空列表 `[]`）及目标客户对应的 `profiles/<客户名>.json`（不存在则跳过）。
3. **锁定公历时间窗口**：结合系统当前日期计算精确起止日期 `[START_DATE, END_DATE]`：
   - 日报默认：最近 24 小时（昨日至今日）；
   - 周报默认：最近 7 天；
   - 用户显式指定时间范围时以用户指定为准。

### 步骤 2：按布尔分桶策略执行检索（必读 `@references/search_playbook.md`）

检索开始前，**必须先读取 `@references/search_playbook.md`**，严格遵守以下配额与并发规范：

1. **单客户检索配额硬上限（3–4 次搜索）**：对每个客户使用布尔组合查询（桶 1：招投标强信号；桶 2：签约/融资/人事/重大公告；桶 3：客户业务关键词；桶 4：竞品同现[仅配置了竞品时执行]）。**单客户联网搜索不得超过 5 次**，禁止把每个词拆成十几条独立搜索耗尽上下文。
2. **官网与公众号补充**：若配置了直达 `watch_targets.news_url` 可调用网页读取工具抓取最新列表；若仅配置了根域名 `official_site`，改用 `site:<域名>` 搜索代替盲抓首页。
3. **内部资料库自适应**：仅当客户配置 `internal_sources.enabled` 为 `true` **且**当前环境可用知识库检索工具时，检索内部档案；若工具不可用或未启用，**静默跳过本子步，严禁报错中断**。
4. **多客户调度策略**：
   - 目标客户 `1–3` 家：在主流程内逐家完成检索；
   - 目标客户 `>= 4` 家：若当前环境支持并行子代理（Subagents），按每组 `2–3` 家客户拆分并行检索汇总；若不支持子代理，按 `priority: "high"` 优先顺序逐家执行，**严禁偷懒漏搜排在后面的客户**。
5. **结构化中间提取**：每搜完一家客户，立即在分析草稿中记下候选五元组：`[客户名 | 正文发布日期 | 事件分类 | 核心事实与金额 | 原始URL]`。

### 步骤 3：日期强核验、去噪与增量去重（必读 `@references/state_and_profiles.md`）

对候选五元组依次执行三道过滤（执行前**读取 `@references/state_and_profiles.md`**）：

1. **日期硬核验**：核对新闻正文或公告落款的**真实发布日期**是否落在 `[START_DATE, END_DATE]` 内。超出时间窗口的往年/往月旧闻一律剔除；若确属近期高价值动态但正文无明确日期，必须标注 `[日期未详]` 且不得放入置顶重大告警。
2. **去噪过滤**：剔除同名异企干扰、纯品牌宣传软文、无实质业务信息的泛行业转载。同一事件多家媒体报道时，仅保留最权威来源（政府采购网/交易所公告/官方号优先）。
3. **语义键增量去重**：按 `state_and_profiles.md` 生成清洗后 URL 与结构化语义键 `客户简称|事件类型|核心标的或金额`，与 `seen_items.json` 比对：
   - URL 相同或语义键实质一致 → 视为已报旧闻，直接跳过；
   - **阶段跃迁例外**：若历史记录为`招标公告`或`预中标/中标候选人`，本次新抓到`正式中标公告/签约`，属于实质进展升级，**必须作为新条目正常上报**。

### 步骤 4：重大事件分级与置顶判定

按下表对通过过滤的新增条目定级：

| 等级 | 判定标准 | 报告呈现方式 |
| :--- | :--- | :--- |
| **🔴 高（置顶告警）** | 1. 中标/预中标/签约金额 **≥ `alert_amount_threshold_wan`（默认 500 万元）**，或虽未披露金额但属国家级/省级/头部央国企核心标段；<br>2. 完成融资、IPO 进展、并购重组、重大对外投资；<br>3. 董事长、总经理、CEO 等一号位任免变动；<br>4. **负面风险**：破产重整、失信被执行、监管重大处罚、重大诉讼、退市风险；<br>5. 命中客户配置的自定义 `alert_keywords`。 | 同时写入报告顶部「⚠️ 今日重大变化」区块 + 本客户明细首位；负面事件必须加注 `🔴 [风险]` 前缀，客观陈述并提示核实；不能确认具体日期的条目禁止评为 🔴 |
| **🟡 中（常规收录）** | 招标公告/采购意向、低于金额阈值的一般中标或合作签约、扩产建厂、新品/新方案发布、定期财报/业绩预告、竞品接触动作 | 正常写入对应客户的分类小节与对比总览表 |
| **⚪ 低（直接舍弃）** | 日常领导视察通稿、普通软文、无具体项目指向的泛行业新闻 | 直接丢弃，不进入报告 |

### 步骤 5：生成结构化报告（必读 `@assets/report_template.md`）

动笔撰写前，**必须读取 `@assets/report_template.md`**，严格遵守以下质量控制准则：

1. **商机映射具象化**：结合 `our_context.offerings`（我方主营产品/解决方案）推导每条高价值动态对我方的具体切入点。若未配置 `our_context`，基于客户所属行业与事件本身给出具体可执行的商务动作（如“跟进招标文件获取截止时间”），**严禁写“建议关注合作机会”这类空泛套话**。
2. **来源标签严格隔离（禁止混淆！）**：
   - 本次公开网络抓取的新增事实：句末附可点击来源 `[来源](真实URL)`；
   - 从 `profiles/<客户名>.json` 读取的往期公开沉淀事件：**必须标注 `[历史轨迹]`**（严禁误标为 `[内部]`！）；
   - 从团队内部知识库检索到的会议纪要/CRM记录：**必须标注 `[内部纪要]`**。
3. **静默客户单行折叠**：本期无任何 🔴/🟡 新增公开动态的客户，**禁止在「二、分客户明细」中展开空白章节或罗列 `- 无`**，统一收拢至明细末尾单行提示：`> 📭 **本期无新增公开动态客户（X 家）**：客户A、客户B...`。
4. **落盘前 5 项强制自检（Self-Check Gate）**：
   - [ ] 每条公开动态均附有搜索结果中真实存在的原始 URL（零编造链接）？
   - [ ] 所有条目发布日期均已核验在时间窗口内（未详者已标 `[日期未详]` 且未置顶）？
   - [ ] `[历史轨迹]` 与 `[内部纪要]` 标签未混用？
   - [ ] 无新增动态的客户已合并折叠，未出现连续空白 `- 无`？
   - [ ] 模板中所有 `{{...}}` 占位符均已替换为真实内容或按规则整段省略？

### 步骤 6：保存报告与更新持久化状态

1. 将校验通过的报告写入 `<当前工作目录>/customer-intel-YYYY-MM-DD.md`（周报为 `customer-intel-week-YYYY-WW.md`）。
2. 按 `@references/state_and_profiles.md` 规范，将新增条目的语义键合并写入 `~/.workbuddy/data/customer-intel-digest/state/seen_items.json`，并将中标/招标/签约/融资/高管变动事件沉淀至对应 `~/.workbuddy/data/customer-intel-digest/profiles/<客户名>.json`（整文件输出合法格式化 JSON，单客户保留上限防止体积膨胀；临时查询未入库客户不写画像）。
3. 在对话中向用户回复：
   - 若存在 🔴 高等级事件，第一行用一句话醒目预警；
   - 附上报告中的「IM 群转发速览」纯文本块，方便用户一键复制发群；
   - 告知完整 Markdown 报告的保存路径。

---

## 四、核心避坑准则（Gotchas — 全模型必守铁律）

1. **宁缺毋滥铁律（零幻觉底线）**：B2B 企业单日或单周无公开新闻是完全正常的客观现象。当某客户乃至全部客户在本期窗口内未检索到真实新动态时，**如实输出“本期无新增公开动态”就是满分交付**；严禁为了凑篇幅把往年旧闻改日期塞入，更严禁凭空编造项目金额或伪造 `example.com` 等虚假链接。
2. **国内标讯平台登录墙绕行**：企查查、天眼查、爱企查、千里马、剑鱼标讯、建管家等商业聚合站详情页普遍有强登录墙或验证码。遇到此类链接，**仅提取搜索摘要（Snippet）中的项目名称与金额线索，随后用项目全称二次检索中国政府采购网（`ccgp.gov.cn`）、中国招标投标公共服务平台、各地公共资源交易中心、央国企采购平台或巨潮资讯网（`cninfo.com.cn`）获取公开原文，禁止对商业登录页反复调用网页抓取工具浪费上下文**。
3. **门户侧边栏“伪今日日期”陷阱**：部分行业网站在页面顶部显示“今日当前日期”，或热门侧边栏混排两年前旧文。核验时间一律以**文章标题正下方发布时间戳**或**公告落款日期**为准。
4. **JSON 写回防损坏规范**：更新 `customers.json`、`seen_items.json`、`profiles/*.json` 时，一律采用**先读取解析 → 内存合并并裁剪超限旧记录 → 整文件覆盖写入合法 JSON** 的方式（确保双引号闭合、数组末尾无多余逗号），避免局部文本切片拼接导致 JSON 语法损坏。

---

## 五、每日定时自动化接入说明

在 WorkBuddy 中创建每日定时任务时，请使用如下自包含提示词（无需依赖历史会话上下文）：

> 请调用 `customer-intel-digest` 技能，读取 `~/.workbuddy/data/customer-intel-digest/customers.json` 中的全部客户与我方配置，抓取最近 24 小时的行业动态与项目招投标信息，生成结构化日报保存至指定归档目录，并同步更新去重状态与客户画像。

---

## 六、参考资源索引（按需加载）

- `@references/onboarding_and_schema.md` — 首次初始化、增删改监控客户或修改我方产品配置时读取
- `@references/customers.example.json` — 首次创建 `customers.json` 时的标准结构参考模板
- `@references/search_playbook.md` — 步骤 2 执行多源检索前必读（布尔分桶检索式与国内信源策略）
- `@references/state_and_profiles.md` — 步骤 3 去重与步骤 6 回写状态/客户画像时必读
- `@assets/report_template.md` — 步骤 5 撰写结构化日报/周报前必读
