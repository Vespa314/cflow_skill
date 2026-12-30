# cflow_skill

面向 [cflow](https://cflow.cc) 的 Agent Skill：笔记、标签、搜索、附件（上传 / 下载 / 数据库 SQL）、评论、时间胶囊、看板操作、EPUB 划线 / 想法与背诵卡。

## 安装

```bash
npx skills add Vespa314/cflow_skill
```

## 依赖

- Python 3 + `requests`
- Access Token（用途为 Agent）：cflow「设置 → 我的账号」创建，用 `python3 scripts/setup_token.py --token "你的token"` 写入本地

## 用法

Agent 在 Skill 目录下执行 `python3 scripts/xxx.py`。完整工具表见 `skills/cflow_skill/SKILL.md`。

背诵卡可直接按编号查询、修改（含同组关系）和删除，例如「查看背诵卡 #7 和 #12」，也可通过 `list_flashcards` 按笔记、牌组与状态（已暂停、问题卡、难记卡）取交集筛选，并可在 `search_memos` 中用 `$flashcard$` / `!$flashcard$` 筛选是否已制卡。按编号查询和删除每批最多 100 张。删除会一并移除对应的学习记录，无法恢复，原笔记保留。

开启 AI 和背诵卡并授予 Agent 读取权限后，可以用 `query_flashcard_study_records` 查询授权范围内非私密笔记正文卡的学习记录。例如「最近 30 天，哪些卡选了超过 2 次『忘了』？」或「查看背诵卡 #81 本周的全部评分」。

## 许可

MIT
