#!/usr/bin/env python3
"""Fetch Personal Agent Atlas data (CC BY 4.0) and update the mirror copy.

Exit 0 always on success; prints CHANGED or UNCHANGED for the caller.
Refuses to write if the payload lacks the expected license/attribution fields.
"""
import hashlib
import json
import pathlib
import sys
import urllib.request

URL = "https://www.personalagentatlas.com/atlas.json"
DEST = pathlib.Path(__file__).parent / "data" / "atlas.json"


def main() -> int:
    req = urllib.request.Request(URL, headers={"User-Agent": "atlas-data-mirror/1.0 (+https://yindbdhwethdb.github.io/atlas/)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
    data = json.loads(raw)
    if data.get("license") != "CC BY 4.0" or data.get("attribution") != "Personal Agent Atlas":
        print("REFUSED: license/attribution fields changed; not writing.", file=sys.stderr)
        return 1
    if not isinstance(data.get("agents"), list) or not data["agents"]:
        print("REFUSED: no agents in payload; not writing.", file=sys.stderr)
        return 1
    old = DEST.read_bytes() if DEST.exists() else b""
    if hashlib.sha256(old).hexdigest() == hashlib.sha256(raw).hexdigest():
        print(f"UNCHANGED checked={data.get('checked')} agents={len(data['agents'])}")
        return 0
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(raw)
    print(f"CHANGED checked={data.get('checked')} agents={len(data['agents'])} bytes={len(raw)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
