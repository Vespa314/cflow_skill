#!/usr/bin/env python3
"""按查询返回的版本批量修改非私密笔记正文卡，省略的字段保留。"""
import argparse

from _flashcards import MAX_BATCH_CARDS, parse_items, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--items", required=True, help=f"1 到 {MAX_BATCH_CARDS} 项的 JSON 数组或 - 从标准输入读取。每项含 memo_id、id、version 和要修改的 front、back、text、extra、tags。")
    args = parser.parse_args()
    items = parse_items(parser, args.items)
    keys = {"memo_id", "id", "version"}
    limits = {"front": 4000, "back": 4000, "text": 6000, "extra": 4000}
    for i, item in enumerate(items):
        if not isinstance(item, dict) or any(type(item.get(k)) is not int or item[k] <= 0 for k in keys):
            parser.error(f"items[{i}] 的 memo_id、id、version 必须是正整数")
        fields = item.keys() - keys
        if not fields or fields - limits.keys() - {"tags"} or ("text" in fields and fields & {"front", "back"}):
            parser.error(f"items[{i}] 只传要改的字段，挖空用 text，问答用 front 或 back，均可改 extra、tags")
        for field in fields & limits.keys():
            value = item[field]
            if not isinstance(value, str) or len(value) > limits[field] or (field != "extra" and not value.strip()):
                parser.error(f"items[{i}].{field} 须为 {limits[field]} 字以内的文本，只有 extra 可清空")
        tags = item.get("tags", [])
        if not isinstance(tags, list) or len(tags) > 30 or any(not isinstance(tag, str) or not 1 <= len(tag.strip()) <= 64 for tag in tags):
            parser.error(f"items[{i}].tags 必须是最多 30 个标签的数组，每个标签 1 到 64 字")
    return request_cards("update_flashcards", items=items)


if __name__ == "__main__":
    raise SystemExit(main())
