# Academic Document Swarm

![validate](https://github.com/Gerrymander357/academic-document-swarm/actions/workflows/validate.yml/badge.svg)
![license](https://img.shields.io/github/license/Gerrymander357/academic-document-swarm)

**Turn isolated AI writers into a source-grounded academic team that reads, challenges, reviews, and ships.**

把“几个会写字的模型”变成一支真正能合作的学术团队：有人精读论文，有人写稿，有人挑战逻辑，有人回原文核验，有人抓版式问题，最后由 reviewer 决定能不能交付。

一套面向开题报告、毕业论文、申报书和长篇学术文档的 **Codex Plugin / Skill**。它不是“让几个模型各写一段”，而是一套可审计、可返工、可追溯的协作系统：

- 固定 8 个角色：writer、fact-checker、reviewer、style editor、format auditor、三个文献精读席位；
- 共享任务板、问题板、决策板、交接记录和审查日志；
- 论文全文/摘要分级核验，关键数字必须回到原文和页码；
- 支持 writer、reviewer、fact-checker 之间的返工和复审循环；
- 本地生成 Markdown、DOCX、PDF，并检查引文、页码、图表跨页和格式；
- 对无法确认的问题强制写入问题板，由用户决定，禁止编造。

## 为什么需要它

普通的多 agent 写作常会退化成“几个窗口各写一份”：任务重复、证据无法追溯、reviewer 指出问题后只改一句话，前后表格、引文和结论仍然互相打架。

Academic Document Swarm 用固定角色、共享黑板和强制复审解决这些问题。它让 agent 可以互相提问、挑战和返工，同时保留权限边界，不允许越权改稿、无限自循环或把猜测写进终稿。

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

## 团队如何工作

`_team/` 是共享大脑：

| 文件 | 作用 |
|---|---|
| `BOARD.md` | 谁负责什么、依赖是什么、当前卡在哪里 |
| `QUESTIONS.md` | 必须向其他角色或用户确认的问题 |
| `DECISIONS.md` | 已锁定、不能无证据推翻的结论 |
| `HANDOFFS.md` | 一个角色如何把成果交给下一个角色 |
| `REVIEW_LOG.md` | 哪一轮发现 P0/P1，是否已经复审关闭 |

`_reading_reports/` 是证据库。每个关键数字都要带原文页码，不能只写“某论文发现……”。Writer 负责改稿，fact-checker 负责证据，reviewer 负责放行，三者不能兼任。

## 设计原则

1. **证据优先**：没有原文/页码的数字不进入正文。
2. **角色分离**：writer 不自审，reviewer 不改稿，fact-checker 不编证据。
3. **上下文优先**：改表格、段落或标题前，先读完整小节和前后依赖。
4. **用户裁决**：无法由材料决定的事情写入问题板，不擅自假设。
5. **可追溯**：每个结论都要能追到角色消息、证据文件和页码。

## License

MIT
