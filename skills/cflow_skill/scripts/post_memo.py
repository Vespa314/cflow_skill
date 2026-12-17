#!/usr/bin/env python3
"""发表memo"""
import argparse

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="发表memo")
    parser.add_argument("--content", required=True, help="memo内容")
    parser.add_argument("--title", default="", help="memo标题")
    parser.add_argument("--spaceId", default="", help="空间ID")
    args = parser.parse_args()

    token = load_token()
    content = args.content.replace("\\n", "\n")
    resp = post(f"{base_url()}/post_memo", headers=auth_headers(token),
        json={"content": content, "title": args.title, "spaceId": args.spaceId})
    print_response(resp, lambda body: has_id(body, "MemoId"))


if __name__ == "__main__":
    main()
