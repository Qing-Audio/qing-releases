#!/usr/bin/env python3
"""Minimal validator for Vibe Access git_release index.json."""

import json
import re
import sys
from pathlib import Path

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "index.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    assert data.get("schemaVersion") == 1, "schemaVersion must be 1"
    assert data.get("edition") in {"hobbist", "fan_club"}, "invalid edition"
    products = data.get("products")
    assert isinstance(products, list) and products, "products must be a non-empty list"

    seen_ids: set[str] = set()
    for p in products:
        pid = p["id"]
        assert pid not in seen_ids, f"duplicate product id: {pid}"
        seen_ids.add(pid)
        for ch_name, ch in p["channels"].items():
            assert ch.get("version"), f"{pid}:{ch_name} missing version"
            for plat, art in ch["artifacts"].items():
                assert isinstance(art["size"], int) and art["size"] > 0, (
                    f"{pid}:{ch_name}:{plat} invalid size"
                )
                assert SHA256_RE.match(art["sha256"]), (
                    f"{pid}:{ch_name}:{plat} invalid sha256"
                )
                sources = art.get("sources")
                assert isinstance(sources, list) and sources, (
                    f"{pid}:{ch_name}:{plat} missing sources"
                )
                for src in sources:
                    if src["kind"] == "git_release":
                        for key in ("repo", "tag", "asset"):
                            assert src.get(key), (
                                f"{pid}:{ch_name}:{plat} git_release missing {key}"
                            )
    print(f"OK: {len(products)} products validated in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
