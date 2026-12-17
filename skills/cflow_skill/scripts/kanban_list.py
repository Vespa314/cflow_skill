#!/usr/bin/env python3
"""获取看板列表"""

from _throttle import get, print_response

from _auth import auth_headers, base_url, load_token


def main():
    token = load_token()
    resp = get(f"{base_url()}/kanban_list", headers=auth_headers(token))
    print_response(resp)


if __name__ == "__main__":
    main()
