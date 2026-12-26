# Academic Document Swarm

一套面向开题报告、毕业论文、申报书和长篇学术文档的 **Codex Plugin / Skill**。它不是“让几个模型各写一段”，而是一套可审计的协作系统：

- 固定 8 个角色：writer、fact-checker、reviewer、style editor、format auditor、三个文献精读席位；
- 共享任务板、问题板、决策板、交接记录和审查日志；
- 论文全文/摘要分级核验，关键数字必须回到原文和页码；
- 支持 writer、reviewer、fact-checker 之间的返工和复审循环；
- 本地生成 Markdown、DOCX、PDF，并检查引文、页码、图表跨页和格式；
- 对无法确认的问题强制写入问题板，由用户决定，禁止编造。

## 目录

- `skills/academic-document-swarm/SKILL.md`：Codex 总工作流
- `skills/academic-document-swarm/references/`：角色、证据、协作、语体与 QA 规范
- `skills/academic-document-swarm/assets/`：可复制的项目黑板和交接模板
- `skills/academic-document-swarm/scripts/`：初始化、引文检查、批注读取和仓库验证脚本
- `evals/evals.json`：技能测试提示
- `.github/workflows/validate.yml`：GitHub Actions 自动验证

## 安装

### 作为 Codex Plugin

将本仓库目录放入 Codex 的插件目录，或在支持 plugin marketplace 的 Codex 环境里导入。插件入口为根目录的 `plugin.json`，Skill 入口为 `skills/academic-document-swarm/SKILL.md`。

### 作为普通 Skill

把 `skills/academic-document-swarm/` 复制到你的 skills 根目录即可。Skill 自带 references、assets 和 scripts，不需要额外安装依赖。

## 初始化项目

```powershell
python skills/academic-document-swarm/scripts/init_workspace.py --root .
```

该命令会创建：

```text
_team/
_reading_reports/
项目上下文交接.md
```

## 运行核心检查

```powershell
python skills/academic-document-swarm/scripts/check_citations.py path/to/document.md
python skills/academic-document-swarm/scripts/read_docx_comments.py path/to/document.docx
python skills/academic-document-swarm/scripts/validate_repo.py .
```

## 最小工作流

```text
主代理界定范围
→ 3 个阅读/写作角色并行
→ 共享黑板互问、挑战、返工
→ fact-checker 裁决
→ reviewer 复审
→ 语体/版式检查
→ 主代理合并交付
```

## 设计原则

1. **证据优先**：没有原文/页码的数字不进入正文。
2. **角色分离**：writer 不自审，reviewer 不改稿，fact-checker 不编证据。
3. **上下文优先**：改表格、段落或标题前，先读完整小节和前后依赖。
4. **用户裁决**：无法由材料决定的事情写入问题板，不擅自假设。
5. **可追溯**：每个结论都要能追到角色消息、证据文件和页码。

## License

MIT
