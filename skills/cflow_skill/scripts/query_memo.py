#!/usr/bin/env python3
"""批量查询笔记"""
import argparse
import json
import sys

from _throttle import get

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="批量查询笔记")
    parser.add_argument("--memo_ids", required=True, nargs="+", help="笔记 ID，可传多个")
    args = parser.parse_args()

    memo_ids = []
    for chunk in args.memo_ids:
        memo_ids.extend(part for part in chunk.split(",") if part)
    if not memo_ids:
        print("错误: --memo_ids 至少需要一个笔记 ID", file=sys.stderr)
        sys.exit(1)

    token = load_token()
    resp = get(f"{base_url()}/query_memo", headers=auth_headers(token),
        params={"memo_ids": ",".join(memo_ids)})
    print(json.dumps(resp.json(), ensure_ascii=False, indent=2))
    if resp.status_code != 200:
        sys.exit(1)


if __name__ == "__main__":
    main()
