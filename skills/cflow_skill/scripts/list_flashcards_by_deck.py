#!/usr/bin/env python3
"""按牌组分页查询授权范围内的非私密笔记正文卡和待确认建议。"""
import argparse

from _flashcards import parse_card_page, request_cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deck_id", type=int, required=True, help="牌组 ID，默认牌组为 0")
    return request_cards("list_flashcards_by_deck", **parse_card_page(parser))


if __name__ == "__main__":
    raise SystemExit(main())
