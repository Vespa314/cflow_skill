#!/usr/bin/env python3
"""下载笔记附件到本地"""
import argparse
import json
import os
import sys
import tempfile
from pathlib import PureWindowsPath

import requests
from _auth import auth_headers, base_url, load_token
from _throttle import post


def _download(url, directory, filename, overwrite):
    if (not isinstance(filename, str) or not filename or filename in (".", "..")
            or filename != PureWindowsPath(filename).name or ":" in filename
            or filename.endswith((" ", ".")) or PureWindowsPath(filename).is_reserved()
            or any(ord(c) < 32 for c in filename)):
        raise ValueError("无效的附件文件名")
    os.makedirs(directory, exist_ok=True)
    dst = os.path.join(directory, filename)
    fd, tmp = tempfile.mkstemp(dir=directory)
    try:
        with os.fdopen(fd, "wb") as f, requests.get(url, stream=True, timeout=300) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=64 * 1024):
                if chunk:
                    f.write(chunk)
        if overwrite:
            os.replace(tmp, dst)
        else:
            os.link(tmp, dst)
        return dst
    finally:
        try:
            os.remove(tmp)
        except FileNotFoundError:
            pass


def main():
    parser = argparse.ArgumentParser(description="下载笔记附件到本地")
    parser.add_argument("--attachment_id", required=True, help="附件 ID（笔记 resourceList 里的 id）")
    parser.add_argument("--dir", default=".", help="保存目录，默认当前目录，不存在会自动创建")
    parser.add_argument("--filename", help="保存文件名，默认用附件原文件名")
    parser.add_argument("--overwrite", action="store_true", help="覆盖同名文件")
    args = parser.parse_args()

    token = load_token()
    resp = post(f"{base_url()}/get_attachment", headers=auth_headers(token),
        json={"attachment_id": args.attachment_id})
    if resp.status_code != 200:
        try:
            result = resp.json()
        except ValueError:
            result = {"msg": resp.text}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)
    info = resp.json()

    filename = args.filename or info.get("filename") or f"attachment_{args.attachment_id}"
    try:
        dst = _download(info["url"], args.dir, filename, args.overwrite)
    except FileExistsError:
        parser.error("已有同名文件，请更换文件名或指定 --overwrite")
    except (requests.RequestException, OSError, ValueError) as exc:
        parser.error(f"下载附件失败，请检查文件名和保存目录（{type(exc).__name__}）")

    print(json.dumps({
        "path": os.path.abspath(dst),
        "filename": filename,
        "size": os.path.getsize(dst),
        "type": info.get("type"),
        "memoId": info.get("memoId"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
