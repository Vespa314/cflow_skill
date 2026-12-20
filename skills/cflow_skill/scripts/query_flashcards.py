#!/usr/bin/env python3
"""按背诵卡编号批量查询正文卡和待确认建议。"""
import argparse

from _flashcards import MAX_BATCH_CARDS, parse_ids, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ids", required=True, nargs="+", help=f"1 到 {MAX_BATCH_CARDS} 个背诵卡 ID，用空格或英文逗号分隔")
    args = parser.parse_args()
    return request_cards("query_flashcards", ids=parse_ids(parser, args.ids, "背诵卡 ID", MAX_BATCH_CARDS))


if __name__ == "__main__":
    raise SystemExit(main())
