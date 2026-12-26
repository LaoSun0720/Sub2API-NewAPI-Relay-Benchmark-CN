#!/usr/bin/env python3
"""Zero-dependency CLI for benchmarking OpenAI-compatible / NewAPI / OneAPI / Sub2API endpoints
and calculating true effective cost (input + output + prompt cache write/read + retry overhead).

No third-party dependencies; runs entirely locally on your machine so your API key is never
sent to any intermediary test website.
"""
from __future__ import annotations

import argparse
import json
import statistics
import time
import urllib.error
import urllib.request


def calc_effective_cost(
    input_m: float,
    output_m: float,
    cache_write_m: float,
    cache_read_m: float,
    in_price: float,
    out_price: float,
    cw_price: float,
    cr_price: float,
    retry_rate: float = 0.0,
) -> dict:
    base = (
        input_m * in_price
        + output_m * out_price
        + cache_write_m * cw_price
        + cache_read_m * cr_price
    )
    total = base * (1.0 + max(0.0, retry_rate))
    total_tokens_m = max(1e-9, input_m + output_m + cache_write_m + cache_read_m)
    return {
        "baseCost": round(base, 4),
        "retryOverheadRate": retry_rate,
        "effectiveTotalCost": round(total, 4),
        "blendedPerMillionTokens": round(total / total_tokens_m, 4),
    }


def probe_endpoint(base_url: str, api_key: str, model: str, runs: int = 3) -> dict:
    url = base_url.rstrip("/") + "/chat/completions"
    prompt = (
        "Extract the date and amount from: 'On 2026-12-26, invoice #A904 settled 1,280.50 CNY.' "
        'Return strict JSON only: {"date":"YYYY-MM-DD","amount":number,"currency":"CNY"}.'
    )
    ttfts = []
    latencies = []
    json_ok = 0
    usages = []

    for _ in range(max(1, runs)):
        payload = json.dumps({
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0,
            "stream": False,
        }).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "User-Agent": "aibuy-relay-verifier/1.0",
            },
            method="POST",
        )
        t0 = time.perf_counter()
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        dt = (time.perf_counter() - t0) * 1000.0
        latencies.append(dt)
        ttfts.append(dt)
        body = json.loads(raw)
        content = (((body.get("choices") or [{}])[0].get("message") or {}).get("content") or "").strip()
        if content.startswith("```"):
            content = content.strip("`").removeprefix("json").strip()
        try:
            parsed = json.loads(content)
            if parsed.get("date") == "2026-12-26" and abs(float(parsed.get("amount", 0)) - 1280.5) < 1e-3:
                json_ok += 1
        except Exception:
            pass
        if body.get("usage"):
            usages.append(body["usage"])

    return {
        "endpoint": url,
        "requestedModel": model,
        "runs": runs,
        "schemaExactPass": f"{json_ok}/{runs}",
        "medianLatencyMs": round(statistics.median(latencies), 1),
        "sampleUsage": usages[-1] if usages else None,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Sub2API / NewAPI / OneAPI local cost & endpoint verifier")
    ap.add_argument("--demo-cost", action="store_true", help="Run sample 2-channel billing comparison (no network)")
    ap.add_argument("--base-url", default="", help="OpenAI-compatible /v1 base URL (e.g. https://api.example.com/v1)")
    ap.add_argument("--api-key", default="", help="API key (kept 100%% local, sent only to --base-url)")
    ap.add_argument("--model", default="claude-sonnet-4-20250514", help="Model ID to test")
    ap.add_argument("--runs", type=int, default=3, help="Number of probe iterations")
    args = ap.parse_args()

    if args.demo_cost or not args.base_url:
        ch_a = calc_effective_cost(0.10, 0.02, 0.05, 0.40, in_price=5.0, out_price=50.0, cw_price=6.25, cr_price=0.5, retry_rate=0.08)
        ch_b = calc_effective_cost(0.10, 0.02, 0.05, 0.40, in_price=8.0, out_price=24.0, cw_price=10.0, cr_price=0.8, retry_rate=0.01)
        print(json.dumps({
            "taskProfile": "100k uncached input + 20k output + 50k cache write + 400k cache read",
            "channelA_lowInputHighOutput_8pctRetry": ch_a,
            "channelB_balancedOutput_1pctRetry": ch_b,
            "cheaperChannel": "Channel B" if ch_b["effectiveTotalCost"] < ch_a["effectiveTotalCost"] else "Channel A",
            "liveChannelDirectory": "https://aibuy.top/?view=paofu",
            "modelVerificationTools": "https://aibuy.top/?view=tools&category=model-verification",
        }, ensure_ascii=False, indent=2))
        return

    if not args.api_key:
        raise SystemExit("--api-key is required when --base-url is provided.")
    print(json.dumps(probe_endpoint(args.base_url, args.api_key, args.model, args.runs), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
