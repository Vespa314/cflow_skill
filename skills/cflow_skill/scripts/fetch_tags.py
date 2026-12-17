#!/usr/bin/env python3
"""拉取tag"""
import argparse

from _throttle import post, print_response
from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="拉取tag")
    parser.add_argument("--space_id", default="", help="空间ID，默认为空")
    args = parser.parse_args()

    token = load_token()
    resp = post(f"{base_url()}/fetch_tags", headers=auth_headers(token),
        json={"space_id": args.space_id})
    print_response(resp)


if __name__ == "__main__":
    main()
