"""Run explicitly configured project quality checks and record evidence."""
import argparse
import json
import re
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--project", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    gates = json.loads(args.config.read_text(encoding="utf-8"))
    seen = set()
    for gate in gates:
        ident = gate["id"]
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", ident) or ident in seen:
            parser.error("Invalid or duplicate gate ID")
        seen.add(ident)
        argv = gate["argv"]
        if not isinstance(argv, list) or not argv or not all(isinstance(x, str) for x in argv):
            parser.error("argv must be a nonempty string list")
    args.output.mkdir(parents=True, exist_ok=True)
    results = []
    for gate in gates:
        ident = gate["id"]
        record = {"gate": ident, "required": gate.get("required", True), "argv": gate["argv"]}
        try:
            result = subprocess.run(gate["argv"], cwd=args.project, capture_output=True,
                                    timeout=gate.get("timeout", 300), check=False)
            for stream in ("stdout", "stderr"):
                path = args.output / f"{ident}.{stream}.log"
                path.write_bytes(getattr(result, stream))
                record[stream] = path.name
            record.update(status="passed" if result.returncode == 0 else "failed",
                          exit_code=result.returncode)
        except (OSError, subprocess.TimeoutExpired) as exc:
            record.update(status="unavailable", reason=type(exc).__name__)
        results.append(record)
    (args.output / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    return int(any(r["required"] and r["status"] != "passed" for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
