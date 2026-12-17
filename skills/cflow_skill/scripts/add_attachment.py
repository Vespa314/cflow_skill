#!/usr/bin/env python3
"""为memo增加附件"""
import argparse
import os

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="为memo增加附件")
    parser.add_argument("--memo_id", type=int, required=True, help="memo ID")
    parser.add_argument("--file", required=True, help="本地文件路径")
    args = parser.parse_args()

    token = load_token()
    with open(args.file, "rb") as f:
        resp = post(f"{base_url()}/add_attachment", headers=auth_headers(token),
            files={"file": (os.path.basename(args.file), f)},
            data={"memo_id": args.memo_id})
    print_response(resp, lambda body: has_id(body, "MemoId", args.memo_id))


if __name__ == "__main__":
    main()
