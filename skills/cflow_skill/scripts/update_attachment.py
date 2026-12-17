#!/usr/bin/env python3
"""覆盖更新已有附件（仅普通附件）"""
import argparse
import os

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="覆盖更新已有附件")
    parser.add_argument("--attachment_id", type=int, required=True, help="附件 ID，即笔记 resourceList 里的 id")
    parser.add_argument("--file", required=True, help="本地文件路径")
    args = parser.parse_args()

    token = load_token()
    with open(args.file, "rb") as f:
        resp = post(f"{base_url()}/update_attachment", headers=auth_headers(token),
            files={"file": (os.path.basename(args.file), f)},
            data={"attachment_id": args.attachment_id}, timeout=120)
    print_response(resp, lambda body: has_id(body, "id", args.attachment_id))


if __name__ == "__main__":
    main()
