---
trigger: glob
globs: "customer-intel-digest/**"
description: "WorkBuddy skill package authoring checklist, frontmatter limits, schema invariants, and guardrail strings for editing customer-intel-digest/."
---

# `customer-intel-digest/` 编辑规范与校验清单

编辑 `customer-intel-digest/` 下任意文件时，必须遵守以下硬性约束（均由 `tools/package_and_verify.py` 自动校验）：

1. **精确文件集与防截断**
   - 保持精确 6 个文件：`SKILL.md`、`assets/report_template.md`、`references/customers.example.json`、`references/onboarding_and_schema.md`、`references/search_playbook.md`、`references/state_and_profiles.md`。
   - 禁止写入运行时数据（`references/customers.json`、`state/seen_items.json`）、已废弃文件或任何脚本。
   - 每个文件须非空且内容完整（校验要求去空白后长度 `>= 200` 字符）。
   - 严格使用 **UTF-8（无 BOM）** 与 **Unix LF (`\n`)**，禁止 CRLF。

2. **`SKILL.md` Frontmatter 限制**
   - 必须保留 `name: customer-intel-digest`、`version`、`author: "Steven的能量场"`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`、`examples_zh`、`examples_en`。
   - WorkBuddy 开放平台解析上限：`examples_zh` 与 `examples_en` **各限定 1–3 条**。
   - 严禁出现内部草稿字段 `agent_created`。

3. **跨文件引用完整性**
   - `SKILL.md` 内所有 `@references/<file>` 与 `@assets/<file>` 引用必须在技能包内真实存在。

4. **核心护栏与契约关键字**
   改动文档措辞时，请保留以下关键契约标记与语义：
   - `SKILL.md`：`~/.workbuddy/data/customer-intel-digest/customers.json`、`[历史轨迹]`、`[内部纪要]`、`宁缺毋滥铁律`
   - `assets/report_template.md`：`本期无新增公开动态客户`、`IM 群转发速览`
   - `references/state_and_profiles.md`：`dedupe_key`
   - `references/search_playbook.md`：包含布尔运算符 ` OR `

5. **`references/customers.example.json` Schema**
   - 必须是合法 JSON，顶层 `version` 为 `2`。
   - 包含 `our_context.offerings` 数组。
   - `customers` 至少包含 2 家虚拟示例客户，且包含 `full_name` 与 `stock_code` 字段；严禁写入真实敏感客户数据。

6. **跨模型稳态写作原则**
   - 维持零脚本纯 Markdown 工作流，指令保持结构清晰、条件明确、自带正反例，确保强模型与轻量模型均能稳定执行且不跨平台依赖 Python/Shell。

7. **修改后必做**
   - 运行 `python3 tools/package_and_verify.py`，确认全部 `[PASS]` 且退出码为 `0`。
