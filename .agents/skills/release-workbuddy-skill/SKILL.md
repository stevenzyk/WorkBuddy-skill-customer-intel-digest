---
name: release-workbuddy-skill
description: Validates, bumps versions, syncs bilingual README metadata, and packages customer-intel-digest into a clean WorkBuddy Marketplace ZIP using tools/package_and_verify.py. Use when preparing a new release, verifying skill package integrity, bumping the version, or building the marketplace upload ZIP. Don't use for actually running customer intelligence web searches or generating customer digest reports.
---

# Release WorkBuddy Skill

用于校验、同步版本号、检查双语文档并打包 `customer-intel-digest` 的标准发布流程。

## 执行步骤

1. **检查工作区状态**
   - 运行 `git status`，确认修改范围仅限于本次发布的目标文件。
   - 确认 `customer-intel-digest/` 内没有未授权的新增文件、运行时用户数据（如 `customers.json`、`seen_items.json`）或临时文件。

2. **版本与文档同步（若升级版本）**
   - 更新 `customer-intel-digest/SKILL.md` frontmatter 中的 `version` 字段（如需，同步更新正文标题版本号）。
   - 核对 `examples_zh` 与 `examples_en` 各为 **1–3 条**，且不存在 `agent_created` 字段。
   - 同步更新 `README.md` 顶部版本号，以及中/英文文档中的打包输出文件名 `dist/customer-intel-digest-v<version>.zip`。
   - 若本次变更涉及报告模板输出结构，同步核对 `examples/sample_report_2026-11-27.md` 与 `README.md` 中的预览片段是否保持一致。

3. **运行完整性校验与确定性打包**
   - 在仓库根目录执行：
     ```bash
     python3 tools/package_and_verify.py
     ```
   - 确认所有检查项均打印 `[PASS]`，且最终输出：
     `ALL CHECKS PASSED (v<version> READY FOR WORKBUDDY MARKETPLACE)`（退出码 `0`）。
   - 若出现 `[FAIL]`，按提示逐项修复后重新执行直至全部通过。

4. **验证产物与 Git 清洁度**
   - 确认生成了 `dist/customer-intel-digest-v<version>.zip`，且压缩包内仅包含 `customer-intel-digest/` 下的精确 6 个文件。
   - 运行 `git status --short`，确认 `dist/` 与任何 `*.zip` 均未被 Git 追踪。

5. **输出发布摘要**
   - 向用户汇总本次变更清单、目标版本号、生成的 ZIP 路径及校验结果。
   - 附上 WorkBuddy 导入指引：在 WorkBuddy 中点击 **添加技能（Add Skill）→ 上传技能（Upload Skill）**，选择 `dist/customer-intel-digest-v<version>.zip`（或导入 `customer-intel-digest/` 目录）。
