#!/usr/bin/env python3
"""列出所有牌组（含空牌组）、可见卡片数和待确认数，默认牌组编号为 0。"""
import argparse

from _flashcards import request_cards


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    return request_cards("list_flashcard_decks")


if __name__ == "__main__":
    raise SystemExit(main())
