# AGENTS.md

本文件为 `WorkBuddy-skill-customer-intel-digest` 仓库提供项目级 Antigravity 规则，在云端 Remote Agents 与本地 App/CLI/IDE 会话中均自动生效。

## 1. 仓库定位与目录职责

- `customer-intel-digest/`：发布到 WorkBuddy 技能市场的纯只读技能核心包，采用**零外部脚本依赖**的纯 Markdown 指令与 JSON 模板架构。
- `tools/package_and_verify.py`：仅使用 Python 3 标准库，负责技能包完整性校验与确定性纯净 ZIP 打包，**禁止引入第三方 pip 依赖**。
- `examples/sample_report_2026-11-27.md`：端到端样例日报输出（基于虚拟示例数据）。
- `dist/` 与 `*.zip`：本地打包产物，已在 `.gitignore` 中忽略，**严禁提交到 Git**。

## 2. 技能包文件结构约束

`customer-intel-digest/` 当前严格限定为以下 **6 个文件**（与 `tools/package_and_verify.py` 的 `EXPECTED_FILES` 一致）：

- `customer-intel-digest/SKILL.md`
- `customer-intel-digest/assets/report_template.md`
- `customer-intel-digest/references/customers.example.json`
- `customer-intel-digest/references/onboarding_and_schema.md`
- `customer-intel-digest/references/search_playbook.md`
- `customer-intel-digest/references/state_and_profiles.md`

约束要求：

- 严禁向 `customer-intel-digest/` 内写入运行时用户数据（如 `references/customers.json`、`state/seen_items.json`）、历史废弃文件（`FORBIDDEN_PATHS`）或可执行脚本。
- 若确需增删技能包文件，必须同步更新 `tools/package_and_verify.py` 中的 `EXPECTED_FILES` 与 `README.md` 中的仓库结构说明。

## 3. 编码、Frontmatter 与架构护栏

- **编码与换行**：`customer-intel-digest/` 下所有文件必须为 **UTF-8（无 BOM）**，严格使用 **Unix LF (`\n`)**，不可出现 CRLF (`\r\n`)。
- **`SKILL.md` 市场元数据**：必须保留 `name: customer-intel-digest`、`version`、`author: "Steven的能量场"`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`、`examples_zh`、`examples_en`；其中 `examples_zh` 与 `examples_en` 各限 **1–3 条**，且严禁包含 `agent_created`。
- **跨文件引用**：`SKILL.md` 中所有 `@references/...` 与 `@assets/...` 引用必须准确指向存在的文件。
- **核心架构契约**：
  - 代码与用户数据物理隔离，持久化配置与状态固定为 `~/.workbuddy/data/customer-intel-digest/`；
  - 保留 `[历史轨迹]` 与 `[内部纪要]` 来源标签严格隔离；
  - 保留 `宁缺毋滥铁律` 防幻觉底线；
  - 保留静默客户单行折叠（`本期无新增公开动态客户`）与 `IM 群转发速览` 模板模块；
  - 保留无脚本语义去重键 `dedupe_key` 与布尔分桶检索语法（` OR `）。
- **示例配置模板**：`references/customers.example.json` 必须为合法 JSON（`version: 2`，含 `our_context.offerings` 及至少 2 家含 `full_name`、`stock_code` 的虚拟示例客户，严禁填写真实敏感客户数据）。

## 4. 文档同步与提交规范

- `README.md` 保持中英双语同步；升级 `version` 时，须同步更新 `README.md` 顶部的版本号以及中/英文文档中的 ZIP 文件名（`dist/customer-intel-digest-v<version>.zip`）。
- Git 提交遵循 Conventional Commits 风格（如 `feat:`、`fix:`、`docs:`、`chore:`）。

## 5. 变更后必跑验证

每次修改 `customer-intel-digest/` 或 `tools/package_and_verify.py` 后，必须运行以下命令并确认输出 `ALL CHECKS PASSED` 且退出码为 `0`：

```bash
python3 tools/package_and_verify.py
```
