"""Zero-dependency Python SDK & CLI for FetchGrid and SocialGrid API."""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any


class FetchGridError(RuntimeError):
    def __init__(self, status: int, code: str, message: str, topup_url: str = "") -> None:
        hint = f" (Top up at: {topup_url})" if topup_url else ""
        super().__init__(f"HTTP {status} [{code}]: {message}{hint}")
        self.status = status
        self.code = code
        self.topup_url = topup_url


class FetchGridClient:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 30.0,
    ) -> None:
        self.api_key = (
            api_key
            or os.environ.get("FETCHGRID_API_KEY")
            or os.environ.get("SOCIALGRID_API_KEY")
            or ""
        ).strip()
        self.base_url = (
            base_url
            or os.environ.get("FETCHGRID_BASE_URL")
            or "https://api.fetchgrid.cc"
        ).rstrip("/")
        self.timeout = float(timeout)

    def request(self, method: str, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        if not self.api_key and path != "/healthz":
            raise FetchGridError(
                401,
                "missing_api_key",
                f"Set FETCHGRID_API_KEY or claim a free instant key in 30s at {self.base_url}/get-api-key?ref=py_sdk",
            )
        headers = {"Accept": "application/json", "User-Agent": "fetchgrid-python/0.1.0"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(f"{self.base_url}{path}", data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                parsed = json.loads(raw)
            except Exception:
                parsed = {}
            raise FetchGridError(
                exc.code,
                str(parsed.get("code") or "http_error"),
                str(parsed.get("message") or raw[:200]),
                str(parsed.get("topupUrl") or ""),
            ) from exc

    def usage(self) -> dict[str, Any]:
        return self.request("GET", "/v1/usage")

    def catalog(self) -> dict[str, Any]:
        return self.request("GET", "/v1/catalog")

    def instagram_profile(self, username: str) -> dict[str, Any]:
        return self.request("POST", "/v1/instagram/profile", {"username": username})

    def instagram_reels(self, username: str, *, include_saves: bool = True, include_shares: bool = True) -> dict[str, Any]:
        return self.request(
            "POST",
            "/v1/instagram/reels",
            {"username": username, "includeSaves": include_saves, "includeShares": include_shares},
        )

    def instagram_account_country(self, username: str, *, country_only: bool = False) -> dict[str, Any]:
        return self.request("POST", "/v1/instagram/about", {"username": username, "countryOnly": country_only})

    def linkedin_company(self, company_slug: str) -> dict[str, Any]:
        return self.request("POST", "/v1/linkedin/company", {"companySlug": company_slug})

    def meta_ads_search(self, query: str, *, country: str = "US", limit: int = 20) -> dict[str, Any]:
        return self.request("POST", "/v1/ads/meta/search", {"query": query, "country": country, "limit": limit})


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help", "help"):
        print(
            "fetchgrid Python CLI — Claim a free key in 30s at https://api.fetchgrid.cc/get-api-key?ref=py_cli\n"
            "Direct engineering & billing contact: social@fetchgrid.cc | api@socialgridapi.social\n"
            "Usage:\n"
            "  fetchgrid usage\n"
            "  fetchgrid ig-profile nike\n"
            "  fetchgrid ig-reels nike\n"
            "  fetchgrid li-company stripe\n"
            "  fetchgrid meta-ads shopify US"
        )
        return
    client = FetchGridClient()
    cmd = args[0]
    target = args[1] if len(args) > 1 else "nike"
    if cmd == "usage":
        out = client.usage()
    elif cmd == "catalog":
        out = client.catalog()
    elif cmd == "ig-profile":
        out = client.instagram_profile(target)
    elif cmd == "ig-reels":
        out = client.instagram_reels(target)
    elif cmd == "ig-country":
        out = client.instagram_account_country(target)
    elif cmd == "li-company":
        out = client.linkedin_company(target)
    elif cmd == "meta-ads":
        out = client.meta_ads_search(target, country=(args[2] if len(args) > 2 else "US"))
    else:
        raise SystemExit(f"Unknown command: {cmd}")
    print(json.dumps(out, indent=2, ensure_ascii=False))
