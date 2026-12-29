"""Report tool hints without launching candidates or printing catalog contents."""

import argparse
import json
import os
import platform
import sys
from pathlib import Path

GROUPS = {
    "web": ("playwright", "selenium", "node", "npm"),
    "android": ("adb", "emulator", "java", "gradle", "appium", "maestro"),
    "ios": ("xcodebuild", "xcrun", "appium", "maestro"),
    "api": ("curl", "pytest"),
    "media": ("ffmpeg", "ffprobe"),
}


def locations(project):
    yield "project", project / "node_modules" / ".bin"
    for folder in ("Scripts", "bin"):
        yield "project", project / ".venv" / folder
    sdks = [(key, Path(os.environ.get(key, ""))) for key in ("ANDROID_HOME", "ANDROID_SDK_ROOT")]
    if os.name == "nt":
        default = Path(os.environ.get("LOCALAPPDATA", "")) / "Android" / "Sdk"
    elif sys.platform == "darwin":
        default = Path.home() / "Library" / "Android" / "sdk"
    else:
        default = Path.home() / "Android" / "Sdk"
    for key, sdk in [*sdks, ("default_sdk", default)]:
        if sdk.is_absolute():
            for folder in ("platform-tools", "emulator"):
                yield key, sdk / folder
    for item in os.get_exec_path():
        directory = Path(item.strip('"'))
        if directory.is_absolute():
            yield "PATH", directory


def catalog_candidates(stream):
    """Keep row numbers only, even when the input includes private URLs."""
    data = stream.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024:
        raise ValueError
    rows = json.loads(data.decode("utf-8-sig"))
    if isinstance(rows, dict):
        rows = rows.get("repos")
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError
    keywords = ("appium", "playwright", "maestro", "selenium", "xcuitest",
                "uiautomator", "automation", "test runner", "e2e", "pytest",
                "自动化测试", "测试框架", "测试用例", "设备回归", "回归测试", "用例执行", "用例实勘")
    hits = []
    for number, row in enumerate(rows, 1):
        fields = (row.get(key) for key in ("name", "id", "description", "summary"))
        hint = " ".join(field.casefold() for field in fields if isinstance(field, str))
        if any(word in hint for word in keywords):
            hits.append({"row": number})
    return hits


def probe(project, groups):
    names = sorted({name for group in groups for name in GROUPS[group]})
    found = {name: [] for name in names}
    suffixes = (".exe", ".cmd", ".bat", ".ps1", "") if os.name == "nt" else ("",)
    seen = set()
    for source, folder in locations(project):
        if folder in seen:
            continue
        seen.add(folder)
        for name in names:
            if any((folder / (name + suffix)).is_file() for suffix in suffixes):
                if source not in found[name]:
                    found[name].append(source)
    markers = ("package.json", "pyproject.toml", "requirements.txt", "gradlew",
               "gradlew.bat", "Package.swift", "AGENTS.md", ".github/workflows")
    return {
        "host": [platform.system(), platform.machine()],
        "python": sys.version.split()[0],
        "guides": ["README.md", "frameworks.md"] + sorted({
            "mobile.md" if group in ("android", "ios") else "checks.md" for group in groups
        }),
        "project_markers": [m for m in markers if (project / m).exists()],
        "file_hints": found,
        "execution": "not_tested",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--group", action="append", choices=GROUPS)
    parser.add_argument("--catalog-stdin", action="store_true",
                        help="read authorized UTF-8 repository JSON from stdin (up to 1 MiB)")
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error("project directory not found")
    result = probe(args.project.absolute(), args.group or GROUPS)
    if args.catalog_stdin:
        try:
            result["catalog_candidates"] = catalog_candidates(sys.stdin.buffer)
        except (ValueError, RecursionError, OSError):
            parser.error("expected a UTF-8 JSON array of repository objects or {repos: [...]} up to 1 MiB")
    print(json.dumps(result, indent=2))
