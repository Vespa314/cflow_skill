"""背诵卡脚本共用的请求与输出。"""
import json
import sys

from _auth import auth_headers, base_url, load_token
from _throttle import post, print_response

MAX_BATCH_CARDS = 100
ACCEPTED_RESULTS = {
    "create_flashcards": ("created", "pending", "duplicate", "submitted"),
    "update_flashcards": ("updated", "unchanged", "submitted"),
    "delete_flashcards": ("deleted", "submitted"),
}


def batch_accepted(body, action, count):
    results = body.get("results") if isinstance(body, dict) else None
    return isinstance(results, list) and len(results) == count and all(
        isinstance(item, dict) and item.get("index") == index and item.get("result") in ACCEPTED_RESULTS[action]
        for index, item in enumerate(results)
    )


def request_cards(action, **payload):
    response = post(
        f"{base_url()}/flashcards/{action}",
        headers=auth_headers(load_token()),
        json=payload,
        timeout=30,
    )
    if action in ACCEPTED_RESULTS:
        print_response(response, lambda body: batch_accepted(body, action, len(payload["items"])))
    else:
        print_response(response)
    return 0


def parse_ids(parser, chunks, label, limit):
    try:
        ids = [int(part) for chunk in chunks for part in chunk.split(",")]
    except ValueError:
        parser.error(f"{label} 必须是正整数")
    if not 1 <= len(ids) <= limit or min(ids) <= 0:
        parser.error(f"请传 1 到 {limit} 个正整数{label}")
    return ids


def parse_items(parser, value):
    try:
        items = json.loads(sys.stdin.read() if value == "-" else value)
    except ValueError as exc:
        parser.error(f"items 不是有效 JSON，{exc}")
    if not isinstance(items, list) or not 1 <= len(items) <= MAX_BATCH_CARDS:
        parser.error(f"items 须为含 1 到 {MAX_BATCH_CARDS} 项的 JSON 数组")
    return items


def parse_card_targets(parser, value, keys):
    items = parse_items(parser, value)
    for i, item in enumerate(items):
        if not isinstance(item, dict) or any(type(item.get(k)) is not int or item[k] <= 0 for k in keys):
            parser.error(f"items[{i}] 的 {'、'.join(sorted(keys))} 必须是正整数")
    return items
