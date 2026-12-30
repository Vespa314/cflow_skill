#!/usr/bin/env python3
"""按笔记、牌组和状态筛选授权范围内的非私密笔记正文卡，所有条件取交集。"""
import argparse

from _flashcards import add_card_scope, parse_card_page, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    add_card_scope(parser)
    parser.add_argument("--filters", nargs="+", action="extend", choices=("paused", "flagged", "leech"),
                        help="paused=已暂停、flagged=问题卡、leech=难记卡。多选须同时满足，省略时也查待确认建议")
    params = parse_card_page(parser)
    filters = params.get("filters", [])
    if len(filters) != len(set(filters)):
        parser.error("--filters 不能有重复项")
    return request_cards("list_flashcards", **params)


if __name__ == "__main__":
    raise SystemExit(main())
