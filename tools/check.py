"""Ordered, fail-fast quality gate shared by local runs and GitHub Actions."""
import collections
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
REPORT = ROOT / "reports" / "after" / "factual.md"
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(
    "# Фактический отчёт\n\n"
    f"Python: {platform.python_version()}; платформа: {platform.platform()}\n\n"
    f"Commit: {os.environ.get('GITHUB_SHA', 'local workspace')}\n\n"
    "Порядок: black → flake8 → CCR001 → pyrefly → vulture → bandit → pytest.\n\n",
    encoding="utf-8",
)


def append(text):
    with REPORT.open("a", encoding="utf-8") as stream:
        stream.write(text)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as stream:
            stream.write(text)


def run(title, args):
    command = [sys.executable, "-m", *args]
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    output = result.stdout + result.stderr
    append(f"## {title}\n\nКоманда: `python -m {' '.join(args)}`\n\n"
           f"Код возврата: **{result.returncode}**\n\n```text\n{output}\n```\n\n")
    print(title, "exit=", result.returncode, flush=True)
    print(output, flush=True)
    return result


def fingerprint(issue):
    return {
        "file": issue["filename"].replace("\\", "/").removeprefix("./"),
        "line": issue["line_number"],
        "rule": issue["test_id"],
        "code_sha256": hashlib.sha256(issue["code"].encode()).hexdigest(),
    }


def main():
    versions = "\n".join(f"- {name}: {importlib.metadata.version(name)}" for name in (
        "black", "flake8", "flake8-cognitive-complexity", "pyrefly", "vulture", "bandit", "pytest"
    ))
    append("## Версии инструментов\n\n" + versions + "\n\n")
    steps = [
        ("1. black", ["black", "--check", "--diff", "src", "tests"]),
        ("2. flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
        ("3. Когнитивная сложность", ["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"]),
        ("4. pyrefly", ["pyrefly", "check"]),
        ("5. vulture", ["vulture", "src", "vulture_whitelist.py"]),
        ("6. bandit", ["bandit", "-r", "src"]),
        ("7. pytest (включая Java-сервер)", ["pytest", "-q"]),
        ("8. Дополнительный vulture: tests", ["vulture", "src", "tests", "vulture_whitelist.py", "vulture_tests_whitelist.py"]),
    ]
    for title, args in steps:
        result = run(title, args)
        if result.returncode:
            details = (result.stdout + result.stderr)[-6000:]
            details = details.replace('%', '%25').replace('\r', '%0D').replace('\n', '%0A')
            print(f"::error title={title}::{details}", flush=True)
            return result.returncode

    result = run("9. Дополнительный bandit: tests (исходные замечания)", ["bandit", "-r", "tests", "-f", "json"])
    if result.returncode not in (0, 1):
        return result.returncode
    audit = json.loads(result.stdout)
    Path("reports/after/bandit-tests.json").write_text(result.stdout, encoding="utf-8")
    actual = sorted([fingerprint(issue) for issue in audit["results"]], key=str)
    expected = json.loads(Path("config/reviewed-test-findings.json").read_text(encoding="utf-8"))
    if audit["errors"] or actual != expected:
        append("**Ошибка:** аудит tests изменился; требуется разбор новых замечаний.\n")
        missing = [item for item in expected if item not in actual]
        added = [item for item in actual if item not in expected]
        print(f"::error title=Bandit tests review::Errors={audit['errors']}; missing={missing}; added={added}", flush=True)
        return 1
    counts = dict(collections.Counter(issue["test_id"] for issue in audit["results"]))
    append(f"Результат сверки с поштучно рассмотренными замечаниями: **успех**.\n\n"
           f"Сырые замечания tests не скрыты: `{counts}`. Обоснования: `reports/analysis.md`.\n\n"
           "**Все обязательные проверки завершились с кодом 0.**\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
