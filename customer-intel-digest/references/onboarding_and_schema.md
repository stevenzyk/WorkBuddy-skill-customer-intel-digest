# 引导式客户配置向导与 Schema 规范（v2）

> **何时读取本文件**：仅当 `~/.workbuddy/data/customer-intel-digest/customers.json` 尚未创建、为空，或用户主动要求「添加/修改/删除/查看监控客户」「设置我方产品信息」时读取。日常直接生成日报无需读取本文件。

---

## 一、引导式配置向导（禁止让用户手写 JSON）

当用户表达“帮我把 XX 加到监控”“初始化客户配置”“修改监控关键词”时，按以下 4 步交互完成：

### 第 1 步：一次性轻量收集核心信息（避免多轮追问打断）

- **首次初始化时**（`customers.json` 不存在），向用户一次问清两件事：
  1. **我方主营业务/产品**（一句话即可，如“我们卖工业 MES 和数据中台”，用于后续自动推导商机切入点；若用户暂不提供可先留空）；
  2. **首批要监控的客户名称**（支持一次输入一个或多个简称/全称）及**最关注的方向**（默认全选：招投标/项目、签约/扩产、竞品动作）。
- **后续新增客户时**，仅确认客户名称与特殊关注点（如特定竞品名、项目关键词）。

### 第 2 步：联网自动补全客户工商与公开底座

用户只要给出客户简称（如“万胜智能”），Agent 自动执行 **1 次联网搜索** 补全以下字段，无需让用户手工查填：
- `full_name`：企业工商注册全称（招投标精准检索必备，如“浙江万胜智能科技股份有限公司”）；
- `industry`：所属细分行业；
- `city`：总部所在城市（用于非上市企业地方新闻检索）；
- `listed` 与 `stock_code`：是否为上市公司及股票代码（如 `300882.SZ`）；
- `watch_targets.official_site`：企业官网域名（若能查到直达新闻中心链接则同步填入 `news_url`）；
- `keywords`：结合客户行业与我方产品 `our_context.offerings`，自动推荐 3–5 个高相关业务关键词。

### 第 3 步：整文件规范写入全局数据目录

1. 若 `~/.workbuddy/data/customer-intel-digest/` 目录不存在，先创建该目录及子目录 `state/`、`profiles/`。
2. 读取现有 `~/.workbuddy/data/customer-intel-digest/customers.json`（若不存在则按下方 Schema 新建 v2 结构，严禁保留 `customers.example.json` 中的示例假客户），合并新增或更新同名客户，更新顶层 `last_updated` 为今日日期，**整文件输出合法 JSON**。
3. 同步按 `@references/state_and_profiles.md` 中的画像骨架初始化 `~/.workbuddy/data/customer-intel-digest/profiles/<客户简称>.json`，将刚查到的静态底座信息写入 `profile` 字段。

### 第 4 步：结构化回显确认

用简明表格向用户展示已保存的配置摘要（客户简称｜企业全称｜行业｜上市代码｜核心关键词｜监控竞品），并提示：*“配置已保存至全局数据目录，是否立即为您抓取今日/近7天动态？”*

---

## 二、`customers.json`（v2）完整字段定义

### 2.1 顶层结构

| 字段路径 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `version` | number | 是 | 固定为 `2` |
| `last_updated` | string | 是 | 最后修改日期 `YYYY-MM-DD` |
| `our_context.company_name` | string | 否 | 我方公司简称 |
| `our_context.offerings` | string[] | 否 | 我方主营产品/解决方案列表（用于报告中精准匹配商机切入点） |
| `our_context.ideal_signals` | string[] | 否 | 我方最看重的商机信号描述（如“新工厂扩产”“数字化招标”） |
| `our_context.alert_amount_threshold_wan` | number | 否 | 触发 🔴 置顶告警的中标/签约金额阈值（单位：万元，默认 `500`） |
| `customers` | object[] | 是 | 监控客户对象数组（建议控制在 1–15 家以保证深度检索质量） |

### 2.2 单个客户对象（`customers[]`）字段说明

| 字段路径 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `name` | string | **是** | 客户常用简称（如 `"万胜智能"`，用于日常新闻检索、报告标题及画像文件名） |
| `full_name` | string | 推荐 | 工商注册全称（如 `"浙江万胜智能科技股份有限公司"`，用于招投标公示精准匹配） |
| `aliases` | string[] | 否 | 曾用名、核心业务子公司简称列表 |
| `industry` | string | **是** | 所属行业（用户未填时由向导联网自动补全） |
| `city` | string | 否 | 总部或核心基地所在城市（非上市企业补充地方媒体检索用） |
| `listed` | boolean | 否 | 是否上市（默认 `false`） |
| `stock_code` | string | 否 | 股票代码（如 `"300882.SZ"`、`"600519.SH"`；`listed: true` 时自动启用财报公告检索） |
| `priority` | string | 否 | 监控优先级：`"high"`（默认）或 `"medium"` |
| `keywords` | string[] | **是** | 业务关注关键词（3–6 个聚焦业务词，如 `["MES", "智能制造", "扩产"]`；通用招投标词已在词库内置，无需重复堆砌） |
| `alert_keywords` | string[] | 否 | 客户专属强提醒词，一旦命中无视金额强制升为 🔴 置顶告警 |
| `watch_targets.official_site` | string | 否 | 客户官网根域名（如 `"https://www.wszn.cn"`） |
| `watch_targets.news_url` | string | 否 | 客户官网“新闻动态/投资者关系”栏目直达 URL |
| `watch_targets.wechat_accounts` | string[] | 否 | 需重点关注的官方微信公众号名称 |
| `watch_targets.competitors` | string[] | 否 | 在该客户处重点盯防的竞争对手名称列表 |
| `internal_sources.enabled` | boolean | 否 | 是否启用团队内部知识库检索（默认 `false`） |
| `internal_sources.queries` | string[] | 否 | 内部知识库检索词列表 |
| `notes` | string | 否 | 销售备注（如当前合作阶段、重点跟进项目背景） |
