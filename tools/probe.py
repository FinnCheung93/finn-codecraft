"""Report local tool hints without launching candidates or reading credentials."""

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


def probe(project, groups):
    index = Path(os.environ.get("FINN_CODECRAFT_TOOLS") or Path.home() / ".finn-codecraft" / "tools.md")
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
        "personal_index": ("invalid_relative_path" if not index.is_absolute() else
                           "found" if index.is_file() else "not_found"),
        "project_markers": [m for m in markers if (project / m).exists()],
        "file_hints": found,
        "execution": "not_tested",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--group", action="append", choices=GROUPS)
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error("project directory not found")
    print(json.dumps(probe(args.project.absolute(), args.group or GROUPS), indent=2))
