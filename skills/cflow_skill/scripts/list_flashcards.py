#!/usr/bin/env python3
"""批量查询非私密笔记正文制作的背诵卡和待确认建议。"""
import argparse

from _flashcards import parse_ids, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--memo_ids", required=True, nargs="+", help="1 到 50 个笔记 ID，用空格或英文逗号分隔")
    parser.add_argument("--after", type=int, default=0, help="首次为 0，后续使用上一页返回的 after，保持笔记 ID 不变")
    args = parser.parse_args()
    ids = parse_ids(parser, args.memo_ids, "笔记 ID", 50)
    if args.after < 0:
        parser.error("after 不能为负数")
    return request_cards("list_flashcards", memo_ids=ids, after=args.after)


if __name__ == "__main__":
    raise SystemExit(main())
