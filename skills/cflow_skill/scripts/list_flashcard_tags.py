#!/usr/bin/env python3
"""查询可复用的背诵卡标签，返回 tags 字符串数组。"""
import argparse

from _flashcards import request_cards


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    return request_cards("list_flashcard_tags")


if __name__ == "__main__":
    raise SystemExit(main())
