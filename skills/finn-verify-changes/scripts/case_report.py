"""Optional, offline bookkeeping for small Markdown case sets. Python 3.10+."""

import argparse
import hashlib
import json
import re
import stat
import sys
from pathlib import Path

STATES = ("pass", "fail", "blocked", "not_run")
DEVICE_NAME = re.compile(r"(?:CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[0-9¹²³]) *(?:\.|$)", re.I)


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


def evidence_digest(root, name):
    """Hash a regular file beneath a caller-selected, stable local directory."""
    if str(root).startswith(("//", "\\\\")) or not str(root).strip():
        raise ValueError("证据目录必须是明确指定的本地目录")
    if not isinstance(name, str) or re.search(r'[:\\<>"|?*\x00-\x1f]', name):
        raise ValueError("证据文件请使用以 / 分隔的相对路径")
    parts = name.split("/")
    if any(not p or p.endswith((" ", ".")) or DEVICE_NAME.match(p) for p in parts):
        raise ValueError("证据路径含空段、相对跳转或保留名称")
    path = Path(root)
    for part in ["", *parts]:
        path = path / part
        info = path.lstat()
        attributes = getattr(info, "st_file_attributes", 0)
        if stat.S_ISLNK(info.st_mode) or (attributes and attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError("证据路径不能经过链接或重解析点")
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("证据必须是普通文件")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_files(rows, root):
    """Local proofs are opt-in. Never infer a root from the report or follow URLs."""
    if root is None:
        if any("sha256" in row for row in rows.values()):
            raise ValueError("记录包含文件摘要，请显式提供 --evidence-root")
        return None
    verified = 0
    for key, row in rows.items():
        if row["status"] not in ("pass", "fail") and "sha256" not in row:
            continue
        expected = row.get("sha256")
        if not isinstance(expected, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", expected):
            raise ValueError(f"{key} 缺少有效的原始 sha256")
        try:
            actual = evidence_digest(root, row["evidence"])
        except (OSError, ValueError) as exc:
            raise ValueError(f"{key} 无法核验本地证据: {exc}") from exc
        if actual != expected.lower():
            raise ValueError(f"{key} 证据文件内容已变化")
        verified += 1
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("init", "check"):
        command = commands.add_parser(action)
        command.add_argument("cases", type=Path)
        command.add_argument("report", type=Path)
        for field in ("candidate", "environment", "run"):
            command.add_argument(f"--{field}", required=True)
        if action == "check":
            command.add_argument("--evidence-root", help="核准的本地证据目录，逐条检查文件及摘要")
    stamp = commands.add_parser("fingerprint", help="输出采集时的相对路径和 SHA-256，不改写报告")
    stamp.add_argument("file", help="相对证据目录的文件路径，使用 / 分隔")
    stamp.add_argument("--evidence-root", required=True)
    args = parser.parse_args()
    try:
        if args.action == "fingerprint":
            value = evidence_digest(args.evidence_root, args.file)
            print(json.dumps({"evidence": args.file, "sha256": value}, ensure_ascii=False))
            return 0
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
    print(f"候选 {args.candidate} · 环境 {args.environment} · 轮次 {args.run}")
    print("以下为用例记录，业务结论仍需核实。")
    for status, keys in groups.items():
        print(f"{status} ({len(keys)}): {', '.join(keys)}")
    try:
        verified = verify_files(data["results"], args.evidence_root)
    except ValueError as exc:
        print(f"证据核验未通过: {exc}", file=sys.stderr)
        return 2
    if verified is None:
        print("仅核对清单，未检查本地文件。")
    else:
        print(f"已核对 {verified} 条本地文件记录，路径与内容摘要匹配。")
    return 0 if len(groups["pass"]) == len(plan["results"]) else 1


if __name__ == "__main__":
    sys.exit(main())
