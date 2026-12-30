#!/usr/bin/env python3
"""搜索笔记"""
import argparse

from _throttle import post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="搜索笔记")
    parser.add_argument("--query", required=True, help="关键词或搜索语法，如 '#微信读书 $flashcard$' 筛选已制卡的读书笔记")
    parser.add_argument("--space_id", default="", help="空间ID，默认为空")
    parser.add_argument("--page", type=int, default=0, help="页码，默认0")
    parser.add_argument("--pagesize", type=int, default=20, help="每页数量，最大100，默认20")
    args = parser.parse_args()

    token = load_token()
    resp = post(f"{base_url()}/search_memos", headers=auth_headers(token),
        json={"query": args.query, "space_id": args.space_id, "page": args.page, "pagesize": args.pagesize})
    print_response(resp)


if __name__ == "__main__":
    main()
