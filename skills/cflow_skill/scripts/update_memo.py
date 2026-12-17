#!/usr/bin/env python3
"""更新memo"""
import argparse
import sys

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="更新memo")
    parser.add_argument("--memo_id", type=int, required=True, help="memo ID")
    parser.add_argument("--content", default=None, help="新内容，传空字符串可清空正文")
    parser.add_argument("--title", default=None, help="新标题，传空字符串可清空标题")
    parser.add_argument("--pin", type=str.lower, choices=("true", "false"), help="是否置顶")
    args = parser.parse_args()

    token = load_token()
    data = {"memo_id": args.memo_id}
    if args.content is not None:
        data["content"] = args.content.replace("\\n", "\n")
    if args.title is not None:
        data["title"] = args.title
    if args.pin is not None:
        data["pin"] = args.pin.lower() == "true"
    if "content" not in data and "title" not in data and "pin" not in data:
        print("错误: --content、--title 和 --pin 不能同时为空", file=sys.stderr)
        sys.exit(1)

    resp = post(f"{base_url()}/update_memo", headers=auth_headers(token), json=data)
    print_response(resp, lambda body: has_id(body, "MemoId", args.memo_id))


if __name__ == "__main__":
    main()
