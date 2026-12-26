#!/usr/bin/env python3
"""按卡片 ID 从大到小查询授权范围内非私密笔记正文卡的学习记录。"""
import argparse

from _flashcards import MAX_BATCH_CARDS, parse_ids, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--period", choices=("today", "yesterday", "last_7_days", "last_30_days",
                                            "this_week", "last_week", "this_month", "last_month"),
                        help="快捷学习日期，默认最近 7 个学习日")
    parser.add_argument("--start_date", help="开始学习日 YYYY-MM-DD，含当天")
    parser.add_argument("--end_date", help="结束学习日 YYYY-MM-DD，含当天")
    parser.add_argument("--deck_id", type=int, help="牌组 ID，0 为默认牌组")
    parser.add_argument("--memo_ids", nargs="+", help="来源笔记 ID，最多 50 个")
    parser.add_argument("--card_ids", nargs="+", help="背诵卡 ID，最多 100 个")
    parser.add_argument("--ratings", nargs="+", choices=("again", "hard", "good", "easy"),
                        help="again=忘了、hard=困难、good=记得、easy=简单，多选合计次数")
    parser.add_argument("--previous_phases", nargs="+", choices=("new", "learning", "review", "relearning"),
                        help="评分前阶段，new=新卡、learning=学习中、review=正式复习、relearning=重学中")
    parser.add_argument("--rating_count_gt", type=int, help="符合条件的评分次数须严格大于该值，默认 0")
    parser.add_argument("--history_limit", type=int, help="每张卡最近几次评分，默认 3，-1 取区间内全部")
    parser.add_argument("--limit", type=int, help="每页 1 到 50 张，默认 20")
    parser.add_argument("--cursor", help="续查时原样传回 next_cursor，保留其他条件")
    args = parser.parse_args()
    if (args.start_date is None) != (args.end_date is None) or (args.period and args.start_date is not None):
        parser.error("--start_date 和 --end_date 必须成对传入，不能与 --period 同用")
    if args.deck_id is not None and args.deck_id < 0:
        parser.error("--deck_id 不能为负数")
    if args.rating_count_gt is not None and args.rating_count_gt < 0:
        parser.error("--rating_count_gt 不能为负数")
    if args.history_limit is not None and args.history_limit != -1 and args.history_limit < 1:
        parser.error("--history_limit 须为正整数或 -1")
    if args.limit is not None and not 1 <= args.limit <= 50:
        parser.error("--limit 须在 1 到 50 之间")
    if args.memo_ids:
        args.memo_ids = parse_ids(parser, args.memo_ids, "笔记 ID", 50)
    if args.card_ids:
        args.card_ids = parse_ids(parser, args.card_ids, "背诵卡 ID", MAX_BATCH_CARDS)
    return request_cards("query_flashcard_study_records", **{k: v for k, v in vars(args).items() if v is not None})


if __name__ == "__main__":
    raise SystemExit(main())
