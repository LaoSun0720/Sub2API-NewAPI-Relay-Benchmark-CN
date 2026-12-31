#!/usr/bin/env python3
"""Zero-dependency CLI for verifying OpenAI / Anthropic / Sub2API / NewAPI endpoints locally.

Features:
1. --check-inflation: Detects fake token multipliers & non-official "unit": "billing_units"
   (e.g. output_tokens = 204 when max_tokens = 120 -> 1.700x hidden billing inflation!).
2. --demo-cost: Offline effective cost calculator (input + output + prompt cache + retry overhead).
3. Default mode: OpenAI-compatible latency & strict-JSON probe.

Your API key is sent ONLY to the --base-url you specify — never to any third-party test website.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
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


def check_claude_token_inflation(base_url: str, api_key: str, model: str = "claude-sonnet-4-6", max_tokens: int = 120) -> dict:
    """Send a bounded max_tokens=120 sequence prompt to Anthropic /v1/messages and detect billing_units / inflation."""
    clean_base = base_url.rstrip("/")
    if clean_base.endswith("/v1"):
        url = clean_base + "/messages"
    else:
        url = clean_base + "/v1/messages"
    prompt = "Output the integers from 1 to 60 separated by single spaces, nothing else."
    payload = json.dumps({
        "model": model,
        "max_tokens": int(max_tokens),
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
            "user-agent": "relay-verifier/2.0",
        },
        method="POST",
    )
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            body = json.loads(resp.read(2 * 1024 * 1024).decode("utf-8"))
            status = resp.status
    except urllib.error.HTTPError as e:
        raw = e.read(65536).decode("utf-8", "ignore")
        return {"ok": False, "status": e.code, "error": raw[:400]}
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)

    usage = body.get("usage") if isinstance(body, dict) else {}
    if not isinstance(usage, dict):
        usage = {}
    out_tok = usage.get("output_tokens")
    in_tok = usage.get("input_tokens")
    unit = usage.get("unit")
    stop_reason = body.get("stop_reason") if isinstance(body, dict) else None
    text_parts = []
    if isinstance(body, dict) and isinstance(body.get("content"), list):
        for blk in body["content"]:
            if isinstance(blk, dict) and blk.get("type") == "text":
                text_parts.append(str(blk.get("text") or ""))
    out_text = "".join(text_parts)

    flags = []
    est_multiplier = None
    if unit is not None and str(unit).strip().lower() not in ("", "tokens"):
        flags.append(f"NON_OFFICIAL_USAGE_UNIT:{unit}")
    if isinstance(out_tok, (int, float)) and out_tok > max_tokens:
        est_multiplier = round(float(out_tok) / float(max_tokens), 3)
        flags.append(f"OUTPUT_EXCEEDS_MAX_TOKENS:{out_tok}>{max_tokens}({est_multiplier}x)")

    return {
        "ok": True,
        "status": status,
        "latencyMs": elapsed_ms,
        "model": model,
        "maxTokensRequested": max_tokens,
        "stopReason": stop_reason,
        "outputChars": len(out_text),
        "inputTokens": in_tok,
        "outputTokens": out_tok,
        "usageUnit": unit,
        "estimatedMultiplier": est_multiplier,
        "verdict": "INFLATED_OR_SUSPICIOUS" if flags else "NORMAL_WITHIN_MAX_TOKENS",
        "flags": flags,
        "rawUsage": usage,
        "requestId": body.get("id") if isinstance(body, dict) else None,
    }


def probe_openai_endpoint(base_url: str, api_key: str, model: str, runs: int = 3) -> dict:
    clean_base = base_url.rstrip("/")
    url = clean_base + "/chat/completions"
    prompt = (
        "Extract the date and amount from: 'On 2026-12-26, invoice #A904 settled 1,280.50 CNY.' "
        'Return strict JSON only: {"date":"YYYY-MM-DD","amount":number,"currency":"CNY"}.'
    )
    latencies = []
    ok_json = 0
    for _ in range(max(1, runs)):
        payload = json.dumps({
            "model": model,
            "temperature": 0,
            "max_tokens": 120,
            "messages": [{"role": "user", "content": prompt}],
        }).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        t0 = time.perf_counter()
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = json.loads(resp.read(2 * 1024 * 1024).decode("utf-8"))
        latencies.append(round((time.perf_counter() - t0) * 1000, 1))
        try:
            content = data["choices"][0]["message"]["content"].strip()
            parsed = json.loads(content)
            if parsed.get("date") == "2026-12-26" and float(parsed.get("amount")) == 1280.5:
                ok_json += 1
        except Exception:
            pass
    return {
        "model": model,
        "runs": len(latencies),
        "strictJsonPass": ok_json,
        "medianMs": statistics.median(latencies) if latencies else None,
        "latenciesMs": latencies,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Local Claude/OpenAI API Multiplier Inflation & Latency Verifier")
    ap.add_argument("--demo-cost", action="store_true", help="Run offline cache/retry cost comparison demo")
    ap.add_argument("--check-inflation", action="store_true", help="Run Anthropic max_tokens=120 billing_units inflation probe")
    ap.add_argument("--base-url", default="", help="Target gateway base URL (e.g. https://example.com)")
    ap.add_argument("--api-key", default="", help="API key (sent ONLY to --base-url)")
    ap.add_argument("--model", default="claude-sonnet-4-6", help="Model name")
    ap.add_argument("--max-tokens", type=int, default=120, help="Hard output ceiling for inflation probe")
    ap.add_argument("--runs", type=int, default=3, help="Number of probe runs for default mode")
    args = ap.parse_args()

    if args.demo_cost:
        a = calc_effective_cost(10, 2, 15, 80, 3, 15, 3.75, 0.3, retry_rate=0.02)
        b = calc_effective_cost(10, 2, 15, 80, 3 * 0.75 * 1.7, 15 * 0.75 * 1.7, 3.75 * 0.75 * 1.7, 0.3 * 0.75 * 1.7, retry_rate=0.10)
        print(json.dumps({"official_1x_clean": a, "fake_0.75x_with_1.7x_inflation": b}, ensure_ascii=False, indent=2))
        return 0

    if not args.base_url or not args.api_key:
        ap.error("--base-url and --api-key are required unless --demo-cost is set")

    if args.check_inflation:
        res = check_claude_token_inflation(args.base_url, args.api_key, args.model, args.max_tokens)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0 if res.get("verdict") == "NORMAL_WITHIN_MAX_TOKENS" else 2

    res = probe_openai_endpoint(args.base_url, args.api_key, args.model, args.runs)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
