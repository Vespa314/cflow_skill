#!/usr/bin/env python3
"""拉取 EPUB 附件里的划线与想法"""
import argparse

from _throttle import get, print_response
from _auth import auth_headers, base_url, load_token


def main():
    parser = argparse.ArgumentParser(description="拉取 EPUB 附件里的划线与想法")
    parser.add_argument("--attachment_id", required=True, help="EPUB 附件 ID（笔记 resourceList 里的 id）")
    parser.add_argument("--kind", choices=["mark", "thought"], help="mark 只要划线，thought 只要想法；不传则两者都返回")
    args = parser.parse_args()

    params = {"attachment_id": args.attachment_id}
    if args.kind:
        params["kind"] = args.kind
    token = load_token()
    resp = get(f"{base_url()}/list_epub_annotations", headers=auth_headers(token), params=params)
    print_response(resp)


if __name__ == "__main__":
    main()
