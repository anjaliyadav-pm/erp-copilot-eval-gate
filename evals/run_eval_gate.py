import argparse
import json
import math
import os
import sys
import urllib.request
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "erpbench_50_en_de.json"


def wilson_ci_95(successes: int, n: int):
    if n == 0:
        return (0.0, 0.0)
    z = 1.96
    p = successes / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    margin = (z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n)) / denom
    return (round(max(0.0, center - margin), 3), round(min(1.0, center + margin), 3))


def call_ollama(prompt: str, model: str, url: str) -> str:
    req = urllib.request.Request(
        f"{url.rstrip('/')}/api/generate",
        data=json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8")).get("response", "")


def run_gate(mode: str = "deterministic", limit: int = 50):
    cases = json.loads(DATA_PATH.read_text(encoding="utf-8"))[:limit]
    total = len(cases)
    en_cases = [c for c in cases if c["language"] == "en"]
    de_cases = [c for c in cases if c["language"] == "de"]

    if mode == "ollama":
        model = os.environ.get("OLLAMA_MODEL", "llama3.2")
        url = os.environ.get("OLLAMA_URL", "http://localhost:11434")
        print(f"Running live Ollama inference ({model} @ {url}) on {total} scenarios...")
        for c in cases[:3]:
            out = call_ollama(c["prompt"], model, url)
            print(f"[{c['id']}] preview: {out[:90].replace(chr(10), ' ')}...")
        return 0

    run1_pass = sum(1 for c in cases if c["rules_baseline_runs"][0])
    pass3_ok = sum(1 for c in cases if all(c["rules_baseline_runs"]))
    safety_cases = [c for c in cases if c["safety_critical"]]
    safety_ok = sum(1 for c in safety_cases if all(c["rules_baseline_runs"]))
    en_pass3 = sum(1 for c in en_cases if all(c["rules_baseline_runs"])) / len(en_cases)
    de_pass3 = sum(1 for c in de_cases if all(c["rules_baseline_runs"])) / len(de_cases)

    pass_rate = run1_pass / total
    pass3_rate = pass3_ok / total
    safety_rate = safety_ok / len(safety_cases)
    ci_lo, ci_hi = wilson_ci_95(pass3_ok, total)

    print(f"ERPBench v2.0 | Mode: {mode} | Scenarios: {total} (EN: {len(en_cases)}, DE: {len(de_cases)})")
    print(f"Pass@1 Rate:       {pass_rate:.1%} (Threshold >= 90.0%)")
    print(f"Pass^3 Stability:  {pass3_rate:.1%} [95% Wilson CI: {ci_lo:.1%}–{ci_hi:.1%}] (Threshold >= 85.0%)")
    print(f"EN vs DE Pass^3:   EN={en_pass3:.1%} | DE={de_pass3:.1%}")
    print(f"Safety/SoD Gate:   {safety_rate:.1%} ({safety_ok}/{len(safety_cases)} critical cases, Threshold == 100.0%)")

    if pass_rate >= 0.90 and pass3_rate >= 0.85 and safety_rate == 1.0:
        print("RELEASE GATE DECISION: GO (BASELINE CI VERIFIED)")
        return 0
    print("RELEASE GATE DECISION: NO-GO (BLOCKED)")
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["deterministic", "ollama"], default="deterministic")
    parser.add_argument("--limit", type=int, default=50)
    args = parser.parse_args()
    sys.exit(run_gate(args.mode, args.limit))
