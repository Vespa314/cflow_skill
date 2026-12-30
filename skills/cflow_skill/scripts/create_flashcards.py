#!/usr/bin/env python3
"""从非私密笔记正文批量制作背诵卡，按结果逐项核对。"""
import argparse

from _flashcards import parse_items, request_cards, validate_sibling


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", required=True, help="本批次唯一标识，1 到 64 字，原样重试时复用")
    parser.add_argument("--pending", action="store_true", help="仅生成待确认建议，默认直接加入")
    parser.add_argument("--items", required=True, help="JSON 数组或 - 从标准输入读取。每项含 memo_id、type。basic/reverse 填 front 和 back，cloze 填 text。可选 quote、deck_id、tags、extra、sibling_card_id（同一笔记的已有卡号）。")
    args = parser.parse_args()
    if not 1 <= len(args.batch.strip()) <= 64:
        parser.error("batch 长度须为 1 到 64 字")
    items = parse_items(parser, args.items)
    for index, item in enumerate(items):
        if not isinstance(item, dict) or item.get("type") not in ("basic", "reverse", "cloze"):
            parser.error(f"items[{index}] 需指定 basic、reverse 或 cloze 题型")
        if type(item.get("memo_id")) is not int or item["memo_id"] <= 0:
            parser.error(f"items[{index}].memo_id 必须是正整数")
        fields = ("text",) if item["type"] == "cloze" else ("front", "back")
        if "quote" in item:
            fields += ("quote",)
        for key in fields:
            if not isinstance(item.get(key), str) or not item[key].strip():
                parser.error(f"items[{index}].{key} 需要非空文本")
        validate_sibling(parser, item, index)
        unknown = item.keys() - {"memo_id", "type", "deck_id", "tags", "extra", "sibling_card_id", *fields}
        if unknown:
            parser.error(f"items[{index}] 仅支持笔记正文制卡，不支持参数 {', '.join(sorted(unknown))}")
    return request_cards("create_flashcards", items=items, batch=args.batch.strip(), pending=args.pending)


if __name__ == "__main__":
    raise SystemExit(main())
