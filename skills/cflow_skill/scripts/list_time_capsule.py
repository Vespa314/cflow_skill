#!/usr/bin/env python3
"""列出时间胶囊"""

from _throttle import get, print_response

from _auth import auth_headers, base_url, load_token


def main():
    token = load_token()
    resp = get(f"{base_url()}/list_time_capsule", headers=auth_headers(token))
    print_response(resp)


if __name__ == "__main__":
    main()
