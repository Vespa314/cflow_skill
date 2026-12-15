"""背诵卡脚本共用的请求与输出。"""
import json
import sys

from _auth import auth_headers, base_url, load_token
from _throttle import post

MAX_BATCH_CARDS = 100


def request_cards(action, **payload):
    response = post(
        f"{base_url()}/flashcards/{action}",
        headers=auth_headers(load_token()),
        json=payload,
        timeout=30,
    )
    print(json.dumps(response.json(), ensure_ascii=False, indent=2))
    return int(not response.ok)


def parse_items(parser, value):
    try:
        items = json.loads(sys.stdin.read() if value == "-" else value)
    except ValueError as exc:
        parser.error(f"items 不是有效 JSON，{exc}")
    if not isinstance(items, list) or not 1 <= len(items) <= MAX_BATCH_CARDS:
        parser.error(f"items 须为含 1 到 {MAX_BATCH_CARDS} 项的 JSON 数组")
    return items
