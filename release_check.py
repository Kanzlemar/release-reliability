"""Check a local HTTP service before promoting a build. Python 3.10+."""
import argparse
from collections import Counter
from http.client import HTTPConnection, HTTPException
import json
import sys

from release_lab import LabService, serve

MAX_BODY = 65536


def path(value):
    if (not value.startswith("/") or value.startswith("//") or
            not value.isascii() or not value.isprintable() or
            any(ch in value for ch in " ?#") or chr(92) in value):
        raise argparse.ArgumentTypeError("use an ASCII path like /products without a query")
    return value


def probe(port, endpoint, required_key=None):
    connection = HTTPConnection("127.0.0.1", port, timeout=2)
    try:
        connection.request("GET", endpoint, headers={"Connection": "close"})
        response = connection.getresponse()
        if response.status != 200:
            return f"http_{response.status}"
        if required_key is not None:
            body = response.read(MAX_BODY + 1)
            if len(body) > MAX_BODY:
                return "body_too_large"
            if response.length:
                return "truncated_body"
            try:
                data = json.loads(body)
            except (ValueError, RecursionError):
                return "invalid_json"
            if not isinstance(data, dict) or required_key not in data:
                return "missing_key"
        return "ok"
    except (OSError, HTTPException):
        return "transport_error"
    finally:
        connection.close()


def check(port, ready, work, samples, min_pct, key):
    readiness = probe(port, ready)
    results = Counter()
    if readiness == "ok":
        for _ in range(samples):
            results[probe(port, work, key)] += 1
    total = sum(results.values())
    passed = total > 0 and 100 * results["ok"] >= min_pct * total
    return {"decision": "pass" if passed else "block", "ready": readiness,
            "samples": total, "minimum_pct": min_pct,
            "success_pct": round(100 * results["ok"] / total, 2) if total else None,
            "outcomes": dict(results)}


def render(report):
    outcomes = ", ".join(f"{n} {name}" for name, n in sorted(report["outcomes"].items()))
    pct = report["success_pct"]
    result = "skipped" if pct is None else f"{pct:g}% ({outcomes})"
    return (f"Readiness   {report['ready']}\n"
            f"Requests    {result}\n"
            f"Minimum     {report['minimum_pct']}%\n"
            f"Decision    {report['decision'].upper()}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--port", type=int, help="port on 127.0.0.1")
    mode.add_argument("--demo", choices=["healthy", "regression"])
    mode.add_argument("--interactive", action="store_true", help="choose a demo in the terminal")
    parser.add_argument("--ready", type=path, default="/ready")
    parser.add_argument("--work", type=path, default="/work")
    parser.add_argument("--samples", type=int, default=20)
    parser.add_argument("--min-pct", type=int, default=95)
    parser.add_argument("--require-key", help="require a top-level JSON key on work responses")
    parser.add_argument("--format", choices=["json", "text"])
    args = parser.parse_args(argv)
    if args.port is not None and not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    if not 1 <= args.samples <= 100 or not 1 <= args.min_pct <= 100:
        parser.error("samples and min-pct must each be between 1 and 100")
    if args.ready == args.work or args.require_key == "":
        parser.error("choose different paths and a nonempty key if used")
    if args.interactive:
        print("Choose a demo   1. Healthy   2. Three HTTP 503s", file=sys.stderr)
        args.demo = {"1": "healthy", "2": "regression"}.get(sys.stdin.readline().strip())
        if not args.demo:
            parser.error("enter 1 or 2")

    def measure(port):
        return check(port, args.ready, args.work, args.samples, args.min_pct, args.require_key)

    if args.demo:
        service = LabService()
        service.activate(args.demo)
        with serve(service) as base:
            report = measure(int(base.rsplit(":", 1)[1]))
        report["demo"] = args.demo
    else:
        report = measure(args.port)

    fmt = args.format or ("text" if sys.stdout.isatty() else "json")
    print(render(report) if fmt == "text" else json.dumps(report, sort_keys=True))
    return int(report["decision"] != "pass")


if __name__ == "__main__":
    raise SystemExit(main())
