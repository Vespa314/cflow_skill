#!/usr/bin/env python3
"""按牌组分页查询授权范围内的非私密笔记正文卡和待确认建议。"""
import argparse

from _flashcards import request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deck_id", type=int, required=True, help="牌组 ID，默认牌组为 0")
    parser.add_argument("--after", type=int, default=0, help="首次为 0，续查时传上一页的 after")
    args = parser.parse_args()
    if args.deck_id < 0 or args.after < 0:
        parser.error("deck_id 和 after 必须是非负整数")
    return request_cards("list_flashcards_by_deck", deck_id=args.deck_id, after=args.after)


if __name__ == "__main__":
    raise SystemExit(main())
