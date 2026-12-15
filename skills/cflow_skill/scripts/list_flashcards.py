#!/usr/bin/env python3
"""批量查询非私密笔记正文制作的背诵卡和待确认建议。"""
import argparse

from _flashcards import request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--memo_ids", required=True, nargs="+", help="1 到 50 个笔记 ID，用空格或英文逗号分隔")
    parser.add_argument("--after", type=int, default=0, help="首次为 0，后续使用上一页返回的 after，保持笔记 ID 不变")
    args = parser.parse_args()
    try:
        ids = [int(part) for chunk in args.memo_ids for part in chunk.split(",")]
    except ValueError:
        parser.error("笔记 ID 必须是正整数")
    if not 1 <= len(ids) <= 50 or min(ids) <= 0 or args.after < 0:
        parser.error("请传 1 到 50 个正整数笔记 ID，after 不能为负数")
    return request_cards("list_flashcards", memo_ids=ids, after=args.after)


if __name__ == "__main__":
    raise SystemExit(main())
