#!/usr/bin/env python3
"""
Tự động cập nhật dữ liệu tạp chí từ OpenAlex API (CC0) & DOAJ API.
Không cần cài thư viện ngoài (chỉ dùng Python standard library).
"""
import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "journals.json"
USER_AGENT = "JournalHubBot/1.0 (https://github.com/; mailto:researcher@example.com)"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"  [WARN] Không thể tải {url}: {exc}")
        return None


def main():
    payload = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    journals = payload.get("journals", [])

    for j in journals:
        issn = (j.get("issn") or "").strip()
        if not issn:
            continue
        print(f"Đang cập nhật: {j['title']} (ISSN: {issn})")

        oa = fetch_json(f"https://api.openalex.org/sources/issn:{issn}")
        if oa:
            stats = oa.get("summary_stats") or {}
            if stats.get("h_index"):
                j["h_index"] = stats["h_index"]
            if stats.get("2yr_mean_citedness") is not None:
                j["openalex_2yr_citedness"] = round(stats["2yr_mean_citedness"], 2)
            if oa.get("apc_usd") is not None:
                j["apc_usd"] = oa["apc_usd"]
            if oa.get("homepage_url") and not j.get("homepage"):
                j["homepage"] = oa["homepage_url"]
            if oa.get("is_in_doaj") and "DOAJ" not in j.get("indexing", []):
                j.setdefault("indexing", []).append("DOAJ")
            if oa.get("is_oa"):
                j["access_model"] = "Diamond OA" if oa.get("apc_usd") == 0 else "Gold OA"

        time.sleep(0.25)

    payload["last_updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    DATA_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Hoàn tất cập nhật {len(journals)} tạp chí.")


if __name__ == "__main__":
    main()
