#!/usr/bin/env python3
"""创建看板分组"""
import argparse

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="创建看板分组")
    parser.add_argument("--kanban_id", required=True, help="看板ID")
    parser.add_argument("--groupName", required=True, help="分组名称")
    args = parser.parse_args()

    token = load_token()
    resp = post(f"{base_url()}/kanban_create_group", headers=auth_headers(token), json={"kanban_id": args.kanban_id, "groupName": args.groupName})
    print_response(resp, lambda body: has_id(body, "groupId"))


if __name__ == "__main__":
    main()
