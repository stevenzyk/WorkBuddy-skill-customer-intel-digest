# customer-intel-digest

WorkBuddy Skill：**客户行业动态与项目信息自动抓取摘要（Customer Intel Digest）**，面向 B2B 销售、BD 与售前团队，自动抓取、核验并汇总目标客户的招投标、签约融资、高管变动与竞品动作，结合我方产品画像提炼商机，输出结构化日报/周报与 IM 群转发速览。

- **当前版本**：`v2.0.0`
- **作者**：Steven的能量场
- **协议**：MIT License

---

## 目录结构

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
├── tools/
│   └── package_and_verify.py             # 自动化结构校验与纯净 zip 打包脚本
├── LICENSE
└── README.md
```

---

## v2.0.0 核心升级要点

1. **零环境依赖全平台兼容**：采用纯 Markdown + 结构化语义键（`dedupe_key` + `clean_url`）增量去重与整文件 JSON 规范写回，无需本地 Python/Shell 脚本，Windows/macOS 与定时任务均可无弹窗稳定运行。
2. **代码与数据物理隔离**：所有持久化配置、去重指纹与客户历史画像统一存放在 `~/.workbuddy/data/customer-intel-digest/`，技能安装目录保持纯净只读，市场升级不丢数据、不阻塞更新；发布包彻底移除示例 `customers.json` 与 `state/`。
3. **跨强弱模型稳态护栏**：
   - 碎片文件由 13 个高内聚收敛为 6 个，减少多跳上下文损耗；
   - 检索采用「每客户 3–4 条布尔分桶 Query」与全称/简称双轨匹配，并附工具语法降级兜底；
   - 新增发布日期硬核验、国内标讯平台登录墙绕行、`[历史轨迹]` 与 `[内部纪要]` 标签严格隔离，以及正反例写作标杆与“宁缺毋滥”防幻觉铁律。
4. **WorkBuddy 开放平台合规**：补齐 `author`、`examples_zh`/`examples_en` 与负向触发边界，移除内部草稿标记 `agent_created`，统一 UTF-8 无 BOM + Unix LF 换行符。

---

## 打包与校验

在仓库根目录执行以下命令，即可校验全部规范并在 `dist/customer-intel-digest.zip` 生成可直接上传 WorkBuddy 开放平台的技能压缩包：

```bash
python3 tools/package_and_verify.py
```
