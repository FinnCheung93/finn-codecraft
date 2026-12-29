"""Optional, offline bookkeeping for small Markdown case sets. Python 3.10+."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

STATES = ("pass", "fail", "blocked", "not_run")


def case_set(raw):
    """This intentionally small format reserves every ## heading for one case."""
    text = raw.decode("utf-8-sig")
    if re.search(r"(?m)^[ \t]*(?:###|\x60{3}|~~~)", text):
        raise ValueError("不支持三级及更深标题或代码围栏。每条用例请用 ## ID 标题")
    cases = {}
    parts = re.split(r"(?m)^[ \t]*##(?!#)", text)
    if any(re.search(r"(?m)^[ \t]*#", part) for part in parts[1:]):
        raise ValueError("用例正文中出现其他标题，请检查用例边界")
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        match = re.fullmatch(r"[ \t]+([A-Za-z0-9][A-Za-z0-9._-]*)[ \t]+(.+)", heading.strip("\r"))
        if not match or not match[2].strip() or not body.strip():
            raise ValueError(f"用例缺少编号、标题或正文: {heading.strip()!r}")
        key = match[1]
        if key in cases:
            raise ValueError(f"重复编号: {key}")
        cases[key] = {"status": "not_run", "actual": "", "evidence": ""}
    if not cases:
        raise ValueError("没有找到 ## ID 标题")
    return cases


def prepare(raw, candidate, environment, run):
    for value in (candidate, environment, run):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("候选、环境和轮次均不能为空")
    return {"case_sha256": hashlib.sha256(raw).hexdigest(),
            "candidate": candidate, "environment": environment, "run": run,
            "results": case_set(raw)}


def unique(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError(f"重复字段或用例: {key}")
        record[key] = value
    return record


def check(plan, record):
    """Validate structure and coverage, never infer behavior or read evidence paths."""
    if not isinstance(record, dict):
        raise ValueError("需要 JSON 对象")
    for field in ("case_sha256", "candidate", "environment", "run"):
        if plan[field] != record.get(field):
            raise ValueError(f"与本轮输入不符: {field}")
    rows = record.get("results")
    if not isinstance(rows, dict) or rows.keys() != plan["results"].keys():
        raise ValueError("记录中的用例编号与原清单不一致")
    groups = {status: [] for status in STATES}
    for key, row in rows.items():
        if not isinstance(row, dict) or row.get("status") not in STATES:
            raise ValueError(f"{key} 状态无效")
        status = row["status"]
        for field in ("actual", "evidence"):
            value = row.get(field)
            needed = status in ("pass", "fail") or (status == "blocked" and field == "actual")
            if not isinstance(value, str) or (needed and not value.strip()):
                raise ValueError(f"{key} 缺少 {field}")
        groups[status].append(key)
    return groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "check"))
    parser.add_argument("cases", type=Path)
    parser.add_argument("report", type=Path)
    for field in ("candidate", "environment", "run"):
        parser.add_argument(f"--{field}", required=True)
    args = parser.parse_args()
    try:
        plan = prepare(args.cases.read_bytes(), args.candidate, args.environment, args.run)
        if args.action == "init":
            with args.report.open("x", encoding="utf-8") as handle:
                json.dump(plan, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
            print(f"已新建记录，识别 {len(plan['results'])} 条，均未执行: {', '.join(plan['results'])}")
            return 0
        data = json.loads(args.report.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        groups = check(plan, data)
    except (ValueError, OSError) as exc:
        print(f"记录无效: {exc}", file=sys.stderr)
        return 2
    print("仅核对记录完整性，证据内容与行为仍需核实。")
    for status, keys in groups.items():
        print(f"{status} ({len(keys)}): {', '.join(keys)}")
    return 0 if len(groups["pass"]) == len(plan["results"]) else 1


if __name__ == "__main__":
    sys.exit(main())
