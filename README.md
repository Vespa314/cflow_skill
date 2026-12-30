# cflow_skill

用 Agent 操作 [cflow](https://cflow.cc) 笔记：创建 / 修改 / 查询 / 搜索 / 标签 / 附件 / 评论 / 时间胶囊 / 看板 / EPUB 划线 / 背诵卡。

## Install

```bash
npx skills add Vespa314/cflow_skill
```

只装这一项：

```bash
npx skills add Vespa314/cflow_skill --skill cflow_skill
```

## Requirements

- Python 3
- `pip install requests`（脚本依赖）
- Access Token（用途为 Agent）：在 cflow「设置 → 我的账号」创建，然后 `python3 scripts/setup_token.py --token "你的token"` 写入本地（存于 `scripts/.auth/token`，已被 gitignore）

可选：

```bash
export CFLOW_BASE_URL=https://api.cflow.cc/v2/agent   # 默认即此
```

## What It Does

安装后，Agent 可通过本 Skill 的 `scripts/` 调用 cflow Agent API，覆盖：

- 空间与标签：`list_space`、`fetch_tags`
- 笔记 CRUD / 附件：`post_memo`、`update_memo`、`query_memo`、`list_memos`、`add_attachment`、`download_attachment`
- 搜索：`search_memos`（语法搜索，支持 `$flashcard$`、`$geometry$` 等过滤）、`query_topic_memos`（语义搜索）
- 评论：`create_comment`（发表 / 回复）、`list_comments`（拉取笔记评论）
- 时间胶囊：`list_time_capsule`（列表）、`query_time_capsule`（查看已送达的单个胶囊）
- 看板：列表、创建、详情、分组、加减笔记等
- 数据库附件：`exec_db`（对 SQLite 数据库附件执行 SQL：查询 / 建表 / 增删改）
- EPUB：`list_epub_annotations`（读取电子书里自己做的划线与想法）
- 背诵卡支持按卡号查询（`query_flashcards`）、按笔记、牌组和状态（暂停卡 / 问题卡 / 难记卡）交集筛选（`list_flashcards`、`list_flashcards_by_deck`）、查看牌组和标签（`list_flashcard_decks`、`list_flashcard_tags`），以及批量制卡、修改（含同组卡片设置）和删除（`create_flashcards`、`update_flashcards`、`delete_flashcards`）。
- 用 `query_flashcard_study_records` 按日期、牌组、笔记或卡号查询学习记录，也可以按评分、评分前的阶段和评分次数筛选卡片。需要题目和答案时，再用 `query_flashcards` 批量查卡。

## How It Works

1. 在 Skill 根目录执行 `python3 scripts/<tool>.py ...`
2. 脚本从 `scripts/.auth/token` 读取 `CFLOW_TOKEN`，请求 cflow Agent API
3. 内置自动频控：5 req/s + 30 req/min 滚动窗口，DB 写入口（`exec_db` / `create_cflow_db`）叠加 1 req/s 桶，超限自动等待、429 按 Retry-After 退避（无需手动间隔）

详细参数与选用策略见 `skills/cflow_skill/SKILL.md`。

## Example Requests

- 「查一下既已暂停又被标记为问题卡的背诵卡」
- 「搜索带 #学习 标签但还没有背诵卡的笔记」
- 「最近 30 天，哪些背诵卡选了超过 2 次『忘了』？列出题目和最近 3 次评分」
- 「列出背诵卡 #81 本周的全部评分」
- 「查看背诵卡 #7 和 #12，给 #7 的补充解释加一个例句」
- 「列出我有哪些空间」
- 「用标签 #工作 搜索笔记」
- 「写一条笔记到 work 空间，标题为周报」
- 「看下笔记 130 有哪些评论，帮我回复一条」
- 「列出我的时间胶囊，打开已经送达的那一条」
- 「把笔记 130 的附件下载到 /tmp」
- 「把笔记 130 加到看板 1 的分组 2」

## Safety / Limitations

- 需要有效的 `CFLOW_TOKEN`；不要把 token 写进仓库或对话记录
- 删除背诵卡会永久删除对应的学习记录，原笔记保留。请先按卡号核对目标。
- 查询学习记录需开启 AI 和背诵卡，并授予 Agent 读取权限。查询范围限于授权的非私密笔记正文卡，包含暂停卡，排除附件卡。
- 私密笔记可能无法查看或更新
- 参数名必须与 Skill 文档表格完全一致（如 `spaceId` ≠ `space_id`）

## License

MIT
