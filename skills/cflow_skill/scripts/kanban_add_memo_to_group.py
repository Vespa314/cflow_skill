#!/usr/bin/env python3
"""添加备忘录到看板分组"""
import argparse

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="添加备忘录到看板分组")
    parser.add_argument("--kanban_id", required=True, help="看板ID")
    parser.add_argument("--group_id", required=True, help="分组ID")
    parser.add_argument("--memoIds", required=True, help="备忘录ID列表，逗号分隔，如 1,2,3")
    parser.add_argument("--kanbanSrc", required=False, help="添加到看板的原因,除非特别说明,否则不要填")
    parser.add_argument("--groupSrc", required=False, help="添加到分组的原因,除非特别说明,否则不要填")
    args = parser.parse_args()

    token = load_token()
    memo_ids = [int(x.strip()) for x in args.memoIds.split(",")]
    payload = {"kanban_id": args.kanban_id, "group_id": args.group_id, "memoIds": memo_ids}
    if args.kanbanSrc:
        payload["kanbanSrc"] = args.kanbanSrc
    if args.groupSrc:
        payload["groupSrc"] = args.groupSrc
    resp = post(f"{base_url()}/kanban_add_memo_to_group", headers=auth_headers(token), json=payload)
    print_response(resp, lambda body: isinstance(body, list) and len(body) == len(memo_ids) and all(
        has_id(item, "memoId", memo_id) for item, memo_id in zip(body, memo_ids)
    ))


if __name__ == "__main__":
    main()
