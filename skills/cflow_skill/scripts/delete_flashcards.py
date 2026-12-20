#!/usr/bin/env python3
"""按查询返回的编号和版本永久删除指定背诵卡及其学习记录。"""
import argparse

from _flashcards import MAX_BATCH_CARDS, parse_card_targets, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--items", required=True, help=f"1 到 {MAX_BATCH_CARDS} 项的 JSON 数组或 - 从标准输入读取。每项仅含 id 和 version。")
    args = parser.parse_args()
    keys = {"id", "version"}
    items = parse_card_targets(parser, args.items, keys)
    seen = set()
    for i, item in enumerate(items):
        if item.keys() != keys or item["id"] in seen:
            parser.error(f"items[{i}] 只能填写 id 和 version，每张卡只传一次")
        seen.add(item["id"])
    return request_cards("delete_flashcards", items=items)


if __name__ == "__main__":
    raise SystemExit(main())
