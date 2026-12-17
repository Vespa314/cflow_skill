#!/usr/bin/env python3
"""创建看板"""
import argparse

from _throttle import has_id, post, print_response

from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="创建看板")
    parser.add_argument("--name", required=True, help="看板名称")
    args = parser.parse_args()

    token = load_token()
    resp = post(f"{base_url()}/kanban_create", headers=auth_headers(token), json={"name": args.name})
    print_response(resp, lambda body: isinstance(body, dict) and has_id(body.get("kanban"), "kanbanId"))


if __name__ == "__main__":
    main()
