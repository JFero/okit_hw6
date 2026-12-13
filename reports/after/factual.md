# Фактический отчёт

Python: 3.12.16; платформа: Windows-11-10.0.26100-SP0

Commit: local workspace

Порядок: black → flake8 → CCR001 → pyrefly → vulture → bandit → pytest.

## Версии инструментов

- black: 26.12.0
- flake8: 7.5.0
- flake8-cognitive-complexity: 0.1.0
- pyrefly: 1.5.3
- vulture: 2.16
- bandit: 1.9.4
- pytest: 8.1.1

## 1. black

Команда: `python -m black --check --diff src tests`

Код возврата: **0**

```text
All done! ✨ 🍰 ✨
17 files would be left unchanged.

```

## 2. flake8

Команда: `python -m flake8 src --extend-ignore=CCR001`

Код возврата: **0**

```text

```

## 3. Когнитивная сложность

Команда: `python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Код возврата: **0**

```text

```

## 4. pyrefly

Команда: `python -m pyrefly check`

Код возврата: **0**

```text
 WARN PYTHONPATH environment variable is set to `C:\Downloads\hws\okit\task6/.tools`. Checks in other environments may not include these paths.
 INFO Checking project configured at `C:\Downloads\hws\okit\task6\pyrefly.toml`
 INFO 0 errors

```

## 5. vulture

Команда: `python -m vulture src vulture_whitelist.py`

Код возврата: **0**

```text

```

## 6. bandit

Команда: `python -m bandit -r src`

Код возврата: **0**

```text
Run started:2026-12-13 13:57:56.655991+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 691
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16

```

## 7. pytest (включая Java-сервер)

Команда: `python -m pytest -q`

Код возврата: **0**

```text
........................................................................ [ 85%]
............                                                             [100%]
84 passed in 7.42s

```

## 8. Дополнительный vulture: tests

Команда: `python -m vulture src tests vulture_whitelist.py vulture_tests_whitelist.py`

Код возврата: **0**

```text

```

## 9. Дополнительный bandit: tests (исходные замечания)

Команда: `python -m bandit -r tests -f json`

Код возврата: **1**

```text
{
  "errors": [],
  "generated_at": "2026-12-13T13:58:06Z",
  "metrics": {
    "_totals": {
      "CONFIDENCE.HIGH": 158,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 33,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 191,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 1383,
      "nosec": 0,
      "skipped_tests": 0
    },
    "tests\\ru\\hse\\client\\TestServerClientSystem.py": {
      "CONFIDENCE.HIGH": 6,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 6,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 67,
      "nosec": 0,
      "skipped_tests": 0
    },
    "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py": {
      "CONFIDENCE.HIGH": 61,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 8,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 69,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 333,
      "nosec": 0,
      "skipped_tests": 0
    },
    "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py": {
      "CONFIDENCE.HIGH": 37,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 37,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 242,
      "nosec": 0,
      "skipped_tests": 0
    },
    "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py": {
      "CONFIDENCE.HIGH": 17,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 9,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 26,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 197,
      "nosec": 0,
      "skipped_tests": 0
    },
    "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py": {
      "CONFIDENCE.HIGH": 23,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 16,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 39,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 466,
      "nosec": 0,
      "skipped_tests": 0
    },
    "tests\\test_regressions.py": {
      "CONFIDENCE.HIGH": 14,
      "CONFIDENCE.LOW": 0,
      "CONFIDENCE.MEDIUM": 0,
      "CONFIDENCE.UNDEFINED": 0,
      "SEVERITY.HIGH": 0,
      "SEVERITY.LOW": 14,
      "SEVERITY.MEDIUM": 0,
      "SEVERITY.UNDEFINED": 0,
      "loc": 78,
      "nosec": 0,
      "skipped_tests": 0
    }
  },
  "results": [
    {
      "code": "3 import pytest\n4 from subprocess import Popen, PIPE, TimeoutExpired\n5 import shutil\n",
      "col_offset": 0,
      "end_col_offset": 50,
      "filename": "tests\\ru\\hse\\client\\TestServerClientSystem.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Consider possible security implications associated with the subprocess module.",
      "line_number": 4,
      "line_range": [
        4
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess",
      "test_id": "B404",
      "test_name": "blacklist"
    },
    {
      "code": "45                 text=True,\n46                 shell=False,\n47             )\n48             try:\n49                 _wait_server(process, log_path)\n50                 yield \"local-server\"\n51             finally:\n52                 try:\n53                     process.communicate(input=\"stop\\n\", timeout=5)\n54                 except TimeoutExpired:\n55                     process.kill()\n",
      "col_offset": 22,
      "end_col_offset": 13,
      "filename": "tests\\ru\\hse\\client\\TestServerClientSystem.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "subprocess call - check for execution of untrusted input.",
      "line_number": 46,
      "line_range": [
        39,
        40,
        41,
        42,
        43,
        44,
        45,
        46,
        47
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html",
      "test_id": "B603",
      "test_name": "subprocess_without_shell_equals_true"
    },
    {
      "code": "69         # assert\n70         assert account is not None\n71         assert account.active_session is not None\n",
      "col_offset": 8,
      "end_col_offset": 34,
      "filename": "tests\\ru\\hse\\client\\TestServerClientSystem.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 70,
      "line_range": [
        70
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "70         assert account is not None\n71         assert account.active_session is not None\n72 \n",
      "col_offset": 8,
      "end_col_offset": 49,
      "filename": "tests\\ru\\hse\\client\\TestServerClientSystem.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 71,
      "line_range": [
        71
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "85         # assert\n86         assert account is not None\n87         assert account.active_session\n",
      "col_offset": 8,
      "end_col_offset": 34,
      "filename": "tests\\ru\\hse\\client\\TestServerClientSystem.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 86,
      "line_range": [
        86
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "86         assert account is not None\n87         assert account.active_session\n88 \n",
      "col_offset": 8,
      "end_col_offset": 37,
      "filename": "tests\\ru\\hse\\client\\TestServerClientSystem.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 87,
      "line_range": [
        87
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "19         correct_login = \"user\"\n20         correct_password = \"somePassword\"\n21         correct_session = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 20,
      "line_range": [
        20
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "34         # assert\n35         assert account is not None, \"Account is null after succeed login\"\n36         assert account.active_session == correct_session, \"Account session is incorrect\"\n",
      "col_offset": 8,
      "end_col_offset": 73,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 35,
      "line_range": [
        35
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "35         assert account is not None, \"Account is null after succeed login\"\n36         assert account.active_session == correct_session, \"Account session is incorrect\"\n37         assert (\n",
      "col_offset": 8,
      "end_col_offset": 88,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 36,
      "line_range": [
        36
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "36         assert account.active_session == correct_session, \"Account session is incorrect\"\n37         assert (\n38             len(account_manager.get_exceptions()) == 0\n39         ), \"Exceptions should be empty after successful login\"\n40 \n",
      "col_offset": 8,
      "end_col_offset": 62,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 37,
      "line_range": [
        37,
        38,
        39
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "43         correct_login = \"user\"\n44         incorrect_password = \"wrongPassword\"  # \u0418\u0441\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u043e: \u0434\u043e\u043b\u0436\u043d\u043e \u043e\u0442\u043b\u0438\u0447\u0430\u0442\u044c\u0441\u044f \u043e\u0442 \u043a\u043e\u0440\u0440\u0435\u043a\u0442\u043d\u043e\u0433\u043e \u043f\u0430\u0440\u043e\u043b\u044f \u0432 \u043a\u043e\u0434\u0435 Java (\u0432 \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u0435 \u043e\u0431\u0430 \u0431\u044b\u043b\u0438 somePassword)\n45 \n",
      "col_offset": 29,
      "end_col_offset": 44,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'wrongPassword'",
      "line_number": 44,
      "line_range": [
        44
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "63         # assert\n64         assert (\n65             account is None\n66         ), \"Account is not null after login with invalid credentials\"\n67         assert (\n",
      "col_offset": 8,
      "end_col_offset": 69,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 64,
      "line_range": [
        64,
        65,
        66
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "66         ), \"Account is not null after login with invalid credentials\"\n67         assert (\n68             len(exceptions) == 1\n69         ), \"AccountManager contains 0 or >1 exceptions after incorrect credentials login\"\n70 \n",
      "col_offset": 8,
      "end_col_offset": 89,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 67,
      "line_range": [
        67,
        68,
        69
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "72             response = exc.response\n73             assert (\n74                 response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD\n75             ), \"Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login\"\n76             assert (\n",
      "col_offset": 12,
      "end_col_offset": 102,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 73,
      "line_range": [
        73,
        74,
        75
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "75             ), \"Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login\"\n76             assert (\n77                 response.body is None\n78             ), \"Response body is not null after incorrect credentials call of login\"\n79         else:\n",
      "col_offset": 12,
      "end_col_offset": 84,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 76,
      "line_range": [
        76,
        77,
        78
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "86         correct_login = \"user\"\n87         incorrect_password = \"somePassword\"\n88         correct_session = 1\n",
      "col_offset": 29,
      "end_col_offset": 43,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 87,
      "line_range": [
        87
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "103         # Asserts\n104         assert (\n105             account is None\n106         ), \"Account \u043d\u0435 \u0434\u043e\u043b\u0436\u0435\u043d \u0431\u044b\u0442\u044c \u0441\u043e\u0437\u0434\u0430\u043d \u043f\u0440\u0438 \u0443\u0436\u0435 \u0441\u0443\u0449\u0435\u0441\u0442\u0432\u0443\u044e\u0449\u0435\u0439 \u0430\u0432\u0442\u043e\u0440\u0438\u0437\u0430\u0446\u0438\u0438\"\n107         assert len(exceptions) == 1, \"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043e\u0448\u0438\u0431\u043e\u043a \u0434\u043e\u043b\u0436\u043d\u043e \u0431\u044b\u0442\u044c \u0440\u043e\u0432\u043d\u043e 1\"\n",
      "col_offset": 8,
      "end_col_offset": 122,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 104,
      "line_range": [
        104,
        105,
        106
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "106         ), \"Account \u043d\u0435 \u0434\u043e\u043b\u0436\u0435\u043d \u0431\u044b\u0442\u044c \u0441\u043e\u0437\u0434\u0430\u043d \u043f\u0440\u0438 \u0443\u0436\u0435 \u0441\u0443\u0449\u0435\u0441\u0442\u0432\u0443\u044e\u0449\u0435\u0439 \u0430\u0432\u0442\u043e\u0440\u0438\u0437\u0430\u0446\u0438\u0438\"\n107         assert len(exceptions) == 1, \"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043e\u0448\u0438\u0431\u043e\u043a \u0434\u043e\u043b\u0436\u043d\u043e \u0431\u044b\u0442\u044c \u0440\u043e\u0432\u043d\u043e 1\"\n108         assert isinstance(\n",
      "col_offset": 8,
      "end_col_offset": 107,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 107,
      "line_range": [
        107
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "107         assert len(exceptions) == 1, \"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043e\u0448\u0438\u0431\u043e\u043a \u0434\u043e\u043b\u0436\u043d\u043e \u0431\u044b\u0442\u044c \u0440\u043e\u0432\u043d\u043e 1\"\n108         assert isinstance(\n109             exc, OperationException\n110         ), \"\u0418\u0441\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u0435 \u0434\u043e\u043b\u0436\u043d\u043e \u0431\u044b\u0442\u044c \u0442\u0438\u043f\u0430 OperationException\"\n111         assert (\n",
      "col_offset": 8,
      "end_col_offset": 83,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 108,
      "line_range": [
        108,
        109,
        110
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "110         ), \"\u0418\u0441\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u0435 \u0434\u043e\u043b\u0436\u043d\u043e \u0431\u044b\u0442\u044c \u0442\u0438\u043f\u0430 OperationException\"\n111         assert (\n112             exc.response.body == correct_session\n113         ), f\"Session_id \u0432 \u043e\u0442\u0432\u0435\u0442\u0435 \u043e\u0442\u043b\u0438\u0447\u0430\u0435\u0442\u0441\u044f \u043e\u0442 {correct_session}\"\n114         assert (\n",
      "col_offset": 8,
      "end_col_offset": 84,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 111,
      "line_range": [
        111,
        112,
        113
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "113         ), f\"Session_id \u0432 \u043e\u0442\u0432\u0435\u0442\u0435 \u043e\u0442\u043b\u0438\u0447\u0430\u0435\u0442\u0441\u044f \u043e\u0442 {correct_session}\"\n114         assert (\n115             exc.response.code == OperationResponse.ALREADY_LOGGED\n116         ), \"\u041d\u0435\u0432\u0435\u0440\u043d\u044b\u0439 \u043a\u043e\u0434 \u043e\u0448\u0438\u0431\u043a\u0438 ALREADY_LOGGED\"\n117 \n",
      "col_offset": 8,
      "end_col_offset": 64,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 114,
      "line_range": [
        114,
        115,
        116
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "120         correct_login = \"user\"\n121         incorrect_password = \"somePassword\"\n122         correct_session = 1\n",
      "col_offset": 29,
      "end_col_offset": 43,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 121,
      "line_range": [
        121
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "141         # Asserts \u0430\u043d\u0430\u043b\u043e\u0433\u0438\u0447\u043d\u044b \u043f\u0440\u0435\u0434\u044b\u0434\u0443\u0449\u0435\u043c\u0443 \u0442\u0435\u0441\u0442\u0443 \u0441 \u043f\u043e\u043f\u0440\u0430\u0432\u043a\u043e\u0439 \u043d\u0430 \u043b\u043e\u043a\u0430\u043b\u044c\u043d\u044b\u0439 \u043a\u0435\u0448:\n142         assert (\n143             account is None\n144         ), \"Account is not null after already logged state from local cache for login\"\n145         assert (\n",
      "col_offset": 8,
      "end_col_offset": 86,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 142,
      "line_range": [
        142,
        143,
        144
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "144         ), \"Account is not null after already logged state from local cache for login\"\n145         assert (\n146             len(exceptions) == 1\n147         ), \"AccountManager contains 0 or >1 errors after already logged state from local cache for login\"\n148         assert isinstance(\n",
      "col_offset": 8,
      "end_col_offset": 105,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 145,
      "line_range": [
        145,
        146,
        147
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "147         ), \"AccountManager contains 0 or >1 errors after already logged state from local cache for login\"\n148         assert isinstance(\n149             exc, OperationException\n150         ), \"Response is null after already logged state from local cache for login\"\n151         assert (\n",
      "col_offset": 8,
      "end_col_offset": 83,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 148,
      "line_range": [
        148,
        149,
        150
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "150         ), \"Response is null after already logged state from local cache for login\"\n151         assert (\n152             exc.response.body == correct_session\n153         ), \"Response body is equal to already logged session after already logged state from local cache for login\"\n154         assert (\n",
      "col_offset": 8,
      "end_col_offset": 115,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 151,
      "line_range": [
        151,
        152,
        153
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "153         ), \"Response body is equal to already logged session after already logged state from local cache for login\"\n154         assert (\n155             exc.response.code == OperationResponse.ALREADY_LOGGED\n156         ), \"Response code is not ALREADY LOGGED after already logged state from local cache for login\"\n157 \n",
      "col_offset": 8,
      "end_col_offset": 102,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 154,
      "line_range": [
        154,
        155,
        156
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "161         correct_login = \"user\"\n162         correct_password = \"somePassword\"\n163         correct_session = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 162,
      "line_range": [
        162
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "180         # assert\n181         assert (\n182             logout_result is True\n183         ), \"False returned after succeed call of logout on correct state and credentials\"\n184         assert (\n",
      "col_offset": 8,
      "end_col_offset": 89,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 181,
      "line_range": [
        181,
        182,
        183
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "183         ), \"False returned after succeed call of logout on correct state and credentials\"\n184         assert (\n185             len(account_manager.get_exceptions()) == 0\n186         ), \"Exceptions happens during succeed call of logout on correct state and credentials\"\n187 \n",
      "col_offset": 8,
      "end_col_offset": 94,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 184,
      "line_range": [
        184,
        185,
        186
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "190         correct_login = \"user\"\n191         correct_password = \"somePassword\"\n192         correct_session = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 191,
      "line_range": [
        191
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "210         # assert\n211         assert (\n212             logout_result is False\n213         ), \"Logout result is true for not_logged code from remote server during logout\"\n214         assert (\n",
      "col_offset": 8,
      "end_col_offset": 87,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 211,
      "line_range": [
        211,
        212,
        213
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "213         ), \"Logout result is true for not_logged code from remote server during logout\"\n214         assert (\n215             len(account_manager.get_exceptions()) == 1\n216         ), \"There are 0 or >1 exceptions for not_logged code from remote server during logout\"\n217         assert (\n",
      "col_offset": 8,
      "end_col_offset": 94,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 214,
      "line_range": [
        214,
        215,
        216
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "216         ), \"There are 0 or >1 exceptions for not_logged code from remote server during logout\"\n217         assert (\n218             exc.response is not None\n219         ), \"Response is null for not_logged code from remote server during logout\"\n220         assert (\n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 217,
      "line_range": [
        217,
        218,
        219
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "219         ), \"Response is null for not_logged code from remote server during logout\"\n220         assert (\n221             exc.response.body is None\n222         ), \"Response body is null for NOT LOGGED not_logged code from remote server during logout\"\n223         assert (\n",
      "col_offset": 8,
      "end_col_offset": 98,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 220,
      "line_range": [
        220,
        221,
        222
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "222         ), \"Response body is null for NOT LOGGED not_logged code from remote server during logout\"\n223         assert (\n224             exc.response.code == OperationResponse.NOT_LOGGED\n225         ), \"Response code is not NOT LOGGED not_logged code from remote server during logout\"\n226 \n",
      "col_offset": 8,
      "end_col_offset": 93,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 223,
      "line_range": [
        223,
        224,
        225
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "229         correct_login = \"user\"\n230         correct_password = \"somePassword\"\n231         correct_session = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 230,
      "line_range": [
        230
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "250         # assert\n251         assert (\n252             logout_result is False\n253         ), \"Logout result is true for logout call with no account in cache\"\n254         assert (\n",
      "col_offset": 8,
      "end_col_offset": 75,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 251,
      "line_range": [
        251,
        252,
        253
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "253         ), \"Logout result is true for logout call with no account in cache\"\n254         assert (\n255             len(account_manager.get_exceptions()) == 1\n256         ), \"There are 0 or >1 exceptions for logout call with no account in cache\"\n257         assert (\n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 254,
      "line_range": [
        254,
        255,
        256
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "256         ), \"There are 0 or >1 exceptions for logout call with no account in cache\"\n257         assert (\n258             exc.response is not None\n259         ), \"Response is null for logout call with no account in cache\"\n260         assert (\n",
      "col_offset": 8,
      "end_col_offset": 70,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 257,
      "line_range": [
        257,
        258,
        259
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "259         ), \"Response is null for logout call with no account in cache\"\n260         assert (\n261             exc.response.body is None\n262         ), \"Response body is not null for logout call with no account in cache\"\n263         assert (\n",
      "col_offset": 8,
      "end_col_offset": 79,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 260,
      "line_range": [
        260,
        261,
        262
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "262         ), \"Response body is not null for logout call with no account in cache\"\n263         assert (\n264             exc.response.code == OperationResponse.NOT_LOGGED\n265         ), \"Response code is not NOT LOGGED for logout call with no account in cache\"\n266 \n",
      "col_offset": 8,
      "end_col_offset": 85,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 263,
      "line_range": [
        263,
        264,
        265
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "275         exc = excinfo.value\n276         assert (\n277             exc is not None\n278         ), \"Exception is null after account manager init with first null argument\"\n279         assert (\n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 276,
      "line_range": [
        276,
        277,
        278
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "278         ), \"Exception is null after account manager init with first null argument\"\n279         assert (\n280             exc.response is not None\n281         ), \"Exception response is null after account manager init with first null argument\"\n282         assert (\n",
      "col_offset": 8,
      "end_col_offset": 91,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 279,
      "line_range": [
        279,
        280,
        281
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "281         ), \"Exception response is null after account manager init with first null argument\"\n282         assert (\n283             exc.response.code == OperationResponse.NULL_ARGUMENT\n284         ), \"Exception response code is not NULL ARGUMENT after account manager init with first null argument\"\n285         assert (\n",
      "col_offset": 8,
      "end_col_offset": 109,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 282,
      "line_range": [
        282,
        283,
        284
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "284         ), \"Exception response code is not NULL ARGUMENT after account manager init with first null argument\"\n285         assert (\n286             exc.response.body is None\n287         ), \"Exception response body is not null after account manager init with first null argument\"\n288 \n",
      "col_offset": 8,
      "end_col_offset": 100,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 285,
      "line_range": [
        285,
        286,
        287
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "295         exc = excinfo.value\n296         assert (\n297             exc is not None\n298         ), \"Exception is null after account manager init with second null argument\"\n299         assert (\n",
      "col_offset": 8,
      "end_col_offset": 83,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 296,
      "line_range": [
        296,
        297,
        298
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "298         ), \"Exception is null after account manager init with second null argument\"\n299         assert (\n300             exc.response is not None\n301         ), \"Exception response is null after account manager init with second null argument\"\n302         assert (\n",
      "col_offset": 8,
      "end_col_offset": 92,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 299,
      "line_range": [
        299,
        300,
        301
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "301         ), \"Exception response is null after account manager init with second null argument\"\n302         assert (\n303             exc.response.code == OperationResponse.NULL_ARGUMENT\n304         ), \"Exception response code is not NULL ARGUMENT after account manager init with second null argument\"\n305         assert (\n",
      "col_offset": 8,
      "end_col_offset": 110,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 302,
      "line_range": [
        302,
        303,
        304
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "304         ), \"Exception response code is not NULL ARGUMENT after account manager init with second null argument\"\n305         assert (\n306             exc.response.body is None\n307         ), \"Exception response body is not null after account manager init with second null argument\"\n308 \n",
      "col_offset": 8,
      "end_col_offset": 101,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 305,
      "line_range": [
        305,
        306,
        307
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "315         exc = excinfo.value\n316         assert (\n317             exc is not None\n318         ), \"Exception is null after account manager init with both null arguments\"\n319         assert (\n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 316,
      "line_range": [
        316,
        317,
        318
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "318         ), \"Exception is null after account manager init with both null arguments\"\n319         assert (\n320             exc.response is not None\n321         ), \"Exception response is null after account manager init with both null arguments\"\n322         assert (\n",
      "col_offset": 8,
      "end_col_offset": 91,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 319,
      "line_range": [
        319,
        320,
        321
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "321         ), \"Exception response is null after account manager init with both null arguments\"\n322         assert (\n323             exc.response.code == OperationResponse.NULL_ARGUMENT\n324         ), \"Exception response code is not NULL ARGUMENT after account manager init with both null arguments\"\n325         assert (\n",
      "col_offset": 8,
      "end_col_offset": 109,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 322,
      "line_range": [
        322,
        323,
        324
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "324         ), \"Exception response code is not NULL ARGUMENT after account manager init with both null arguments\"\n325         assert (\n326             exc.response.body is None\n327         ), \"Exception response body is not null after account manager init with both null arguments\"\n328 \n",
      "col_offset": 8,
      "end_col_offset": 100,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 325,
      "line_range": [
        325,
        326,
        327
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "341         # Assert\n342         assert (\n343             account is None\n344         ), \"Account is not null after login call with first null argument\"\n345         assert (\n",
      "col_offset": 8,
      "end_col_offset": 74,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 342,
      "line_range": [
        342,
        343,
        344
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "344         ), \"Account is not null after login call with first null argument\"\n345         assert (\n346             len(exceptions) == 1\n347         ), \"There are 0 or >1 exceptions after login call with first null argument\"\n348         assert (\n",
      "col_offset": 8,
      "end_col_offset": 83,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 345,
      "line_range": [
        345,
        346,
        347
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "347         ), \"There are 0 or >1 exceptions after login call with first null argument\"\n348         assert (\n349             exc.response is not None\n350         ), \"Exception response is null after login call with first null argument\"\n351         assert (\n",
      "col_offset": 8,
      "end_col_offset": 81,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 348,
      "line_range": [
        348,
        349,
        350
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "350         ), \"Exception response is null after login call with first null argument\"\n351         assert (\n352             exc.response.code == OperationResponse.NULL_ARGUMENT\n353         ), \"Exception response code is not NULL ARGUMENT after login call with first null argument\"\n354         assert (\n",
      "col_offset": 8,
      "end_col_offset": 99,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 351,
      "line_range": [
        351,
        352,
        353
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "353         ), \"Exception response code is not NULL ARGUMENT after login call with first null argument\"\n354         assert (\n355             exc.response.body is None\n356         ), \"Exception response body is not null after login call with first null argument\"\n357 \n",
      "col_offset": 8,
      "end_col_offset": 90,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 354,
      "line_range": [
        354,
        355,
        356
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "367         # assert\n368         assert (\n369             account is None\n370         ), \"Account is not null after login call with second null argument\"\n371         assert (\n",
      "col_offset": 8,
      "end_col_offset": 75,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 368,
      "line_range": [
        368,
        369,
        370
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "370         ), \"Account is not null after login call with second null argument\"\n371         assert (\n372             len(exceptions) == 1\n373         ), \"There are 0 or >1 exceptions after login call with second null argument\"\n374         assert (\n",
      "col_offset": 8,
      "end_col_offset": 84,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 371,
      "line_range": [
        371,
        372,
        373
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "373         ), \"There are 0 or >1 exceptions after login call with second null argument\"\n374         assert (\n375             exc.response is not None\n376         ), \"Exception response is null after login call with second null argument\"\n377         assert (\n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 374,
      "line_range": [
        374,
        375,
        376
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "376         ), \"Exception response is null after login call with second null argument\"\n377         assert (\n378             exc.response.code == OperationResponse.NULL_ARGUMENT\n379         ), \"Exception response code is not NULL ARGUMENT after login call with second null argument\"\n380         assert (\n",
      "col_offset": 8,
      "end_col_offset": 100,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 377,
      "line_range": [
        377,
        378,
        379
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "379         ), \"Exception response code is not NULL ARGUMENT after login call with second null argument\"\n380         assert (\n381             exc.response.body is None\n382         ), \"Exception response body is not null after login call with second null argument\"\n383 \n",
      "col_offset": 8,
      "end_col_offset": 91,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 380,
      "line_range": [
        380,
        381,
        382
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "393         # assert\n394         assert (\n395             not logout_result\n396         ), \"Logout result is true after logout call with null argument\"\n397         assert (\n",
      "col_offset": 8,
      "end_col_offset": 71,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 394,
      "line_range": [
        394,
        395,
        396
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "396         ), \"Logout result is true after logout call with null argument\"\n397         assert (\n398             len(exceptions) == 1\n399         ), \"There are 0 or >1 exceptions after logout call with null argument\"\n400         assert (\n",
      "col_offset": 8,
      "end_col_offset": 78,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 397,
      "line_range": [
        397,
        398,
        399
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "399         ), \"There are 0 or >1 exceptions after logout call with null argument\"\n400         assert (\n401             exc.response is not None\n402         ), \"Exception response is null after logout call with null argument\"\n403         assert (\n",
      "col_offset": 8,
      "end_col_offset": 76,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 400,
      "line_range": [
        400,
        401,
        402
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "402         ), \"Exception response is null after logout call with null argument\"\n403         assert (\n404             exc.response.code == OperationResponse.NULL_ARGUMENT\n405         ), \"Exception response code is not NULL ARGUMENT after logout call with null argument\"\n406         assert (\n",
      "col_offset": 8,
      "end_col_offset": 94,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 403,
      "line_range": [
        403,
        404,
        405
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "405         ), \"Exception response code is not NULL ARGUMENT after logout call with null argument\"\n406         assert (\n407             exc.response.body is None\n408         ), \"Exception response body is not null after logout call with null argument\"\n409 \n",
      "col_offset": 8,
      "end_col_offset": 85,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 406,
      "line_range": [
        406,
        407,
        408
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "412         correct_login = \"user\"\n413         correct_password = \"somePassword\"\n414         correct_session = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 413,
      "line_range": [
        413
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "436         # assert\n437         assert (\n438             not logout_result\n439         ), \"logout result is true for logout call with server answer INCORRECT SESSION\"\n440         assert (\n",
      "col_offset": 8,
      "end_col_offset": 87,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 437,
      "line_range": [
        437,
        438,
        439
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "439         ), \"logout result is true for logout call with server answer INCORRECT SESSION\"\n440         assert (\n441             len(exceptions) == 1\n442         ), \"There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION\"\n443         assert (\n",
      "col_offset": 8,
      "end_col_offset": 94,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 440,
      "line_range": [
        440,
        441,
        442
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "442         ), \"There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION\"\n443         assert (\n444             exc.response is not None\n445         ), \"Exception response is null for logout call with server answer INCORRECT SESSION\"\n446         assert (\n",
      "col_offset": 8,
      "end_col_offset": 92,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 443,
      "line_range": [
        443,
        444,
        445
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "445         ), \"Exception response is null for logout call with server answer INCORRECT SESSION\"\n446         assert (\n447             exc.response.code == OperationResponse.INCORRECT_SESSION\n448         ), \"Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION\"\n449         assert (\n",
      "col_offset": 8,
      "end_col_offset": 114,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 446,
      "line_range": [
        446,
        447,
        448
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "448         ), \"Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION\"\n449         assert (\n450             exc.response.body is None\n451         ), \"Exception response body is not null for logout call with server answer INCORRECT SESSION\"\n",
      "col_offset": 8,
      "end_col_offset": 101,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountManagerAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 449,
      "line_range": [
        449,
        450,
        451
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "26         # assert\n27         assert (\n28             response is not None\n29         ), \"Deposit function return is null for connection error\"\n30         assert (\n",
      "col_offset": 8,
      "end_col_offset": 65,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 27,
      "line_range": [
        27,
        28,
        29
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "29         ), \"Deposit function return is null for connection error\"\n30         assert (\n31             response.code == OperationResponse.CONNECTION_ERROR\n32         ), \"Error code incorrect during deposit\"\n33         assert response.body is None, \"Body should be null for connection error\"\n",
      "col_offset": 8,
      "end_col_offset": 48,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 30,
      "line_range": [
        30,
        31,
        32
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "32         ), \"Error code incorrect during deposit\"\n33         assert response.body is None, \"Body should be null for connection error\"\n34 \n",
      "col_offset": 8,
      "end_col_offset": 80,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 33,
      "line_range": [
        33
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "56         # assert\n57         assert response is not None, \"Response is null for correct deposit\"\n58         assert (\n",
      "col_offset": 8,
      "end_col_offset": 75,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 57,
      "line_range": [
        57
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "57         assert response is not None, \"Response is null for correct deposit\"\n58         assert (\n59             response.code == OperationResponse.SUCCEED\n60         ), \"Response code is not succeed for correct deposit\"\n61         assert (\n",
      "col_offset": 8,
      "end_col_offset": 61,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 58,
      "line_range": [
        58,
        59,
        60
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "60         ), \"Response code is not succeed for correct deposit\"\n61         assert (\n62             response.body is not None\n63         ), \"Response data field is null for correct deposit\"\n64         assert isinstance(\n",
      "col_offset": 8,
      "end_col_offset": 60,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 61,
      "line_range": [
        61,
        62,
        63
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "63         ), \"Response data field is null for correct deposit\"\n64         assert isinstance(\n65             response.body, float\n66         ), \"Response data field value has incorrect type for correct deposit\"\n67         assert math.isclose(\n",
      "col_offset": 8,
      "end_col_offset": 77,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 64,
      "line_range": [
        64,
        65,
        66
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "66         ), \"Response data field value has incorrect type for correct deposit\"\n67         assert math.isclose(\n68             response.body, delta_correct, rel_tol=1e-3\n69         ), \"Returned balance after correct deposit is not equal to value added by deposit\"\n70 \n",
      "col_offset": 8,
      "end_col_offset": 90,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 67,
      "line_range": [
        67,
        68,
        69
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "98         code_message = OperationResponse.code_to_error_message(exception_code)\n99         assert (\n100             response is not None\n101         ), f\"Response is null on deposit with system code({code_message})\"\n102         assert (\n",
      "col_offset": 8,
      "end_col_offset": 74,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 99,
      "line_range": [
        99,
        100,
        101
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "101         ), f\"Response is null on deposit with system code({code_message})\"\n102         assert (\n103             response.code == exception_code\n104         ), f\"Response return value is not expected system code for incorrect deposit ({code_message})\"\n105         assert (\n",
      "col_offset": 8,
      "end_col_offset": 102,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 102,
      "line_range": [
        102,
        103,
        104
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "104         ), f\"Response return value is not expected system code for incorrect deposit ({code_message})\"\n105         assert (\n106             response.body is None\n107         ), f\"Reponse data field is not null for server code where it needs to be so({code_message})\"\n108 \n",
      "col_offset": 8,
      "end_col_offset": 100,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 105,
      "line_range": [
        105,
        106,
        107
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "120         # assert\n121         assert (\n122             response is not None\n123         ), \"Response is not null for withdraw on not connected account\"\n124         assert (\n",
      "col_offset": 8,
      "end_col_offset": 71,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 121,
      "line_range": [
        121,
        122,
        123
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "123         ), \"Response is not null for withdraw on not connected account\"\n124         assert (\n125             response.code == OperationResponse.CONNECTION_ERROR\n126         ), \"Response code is not connection error for not connected account and withdraw call\"\n127         assert (\n",
      "col_offset": 8,
      "end_col_offset": 94,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 124,
      "line_range": [
        124,
        125,
        126
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "126         ), \"Response code is not connection error for not connected account and withdraw call\"\n127         assert (\n128             response.body is None\n129         ), \"Response code is not null for withdraw on not connected account\"\n130 \n",
      "col_offset": 8,
      "end_col_offset": 76,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 127,
      "line_range": [
        127,
        128,
        129
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "151         # Assert\n152         assert response is not None, \"Response is null for too-much call on withdraw\"\n153         assert (\n",
      "col_offset": 8,
      "end_col_offset": 85,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 152,
      "line_range": [
        152
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "152         assert response is not None, \"Response is null for too-much call on withdraw\"\n153         assert (\n154             response.code == OperationResponse.NO_MONEY\n155         ), \"Response code is not NO_MONEY for too-much withdraw call\"\n156         assert math.isclose(\n",
      "col_offset": 8,
      "end_col_offset": 69,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 153,
      "line_range": [
        153,
        154,
        155
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "155         ), \"Response code is not NO_MONEY for too-much withdraw call\"\n156         assert math.isclose(\n157             response.body, init_balance, rel_tol=1e-3\n158         ), \"Response data is not a start balance for NO_MONEY on too-much withdraw\"\n159 \n",
      "col_offset": 8,
      "end_col_offset": 83,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 156,
      "line_range": [
        156,
        157,
        158
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "187         # assert\n188         assert response is not None, \"Response is null for correct withdraw\"\n189         assert (\n",
      "col_offset": 8,
      "end_col_offset": 76,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 188,
      "line_range": [
        188
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "188         assert response is not None, \"Response is null for correct withdraw\"\n189         assert (\n190             response.code == OperationResponse.SUCCEED\n191         ), \"Response code is not Succeed for correct withdraw\"\n192         assert (\n",
      "col_offset": 8,
      "end_col_offset": 62,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 189,
      "line_range": [
        189,
        190,
        191
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "191         ), \"Response code is not Succeed for correct withdraw\"\n192         assert (\n193             response.body is not None\n194         ), \"Response data is null when it needs to be not-null for correct withdraw\"\n195         assert isinstance(\n",
      "col_offset": 8,
      "end_col_offset": 84,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 192,
      "line_range": [
        192,
        193,
        194
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "194         ), \"Response data is null when it needs to be not-null for correct withdraw\"\n195         assert isinstance(\n196             response.body, float\n197         ), \"Response data type is not Double as expected for correct withdraw\"\n198         assert math.isclose(\n",
      "col_offset": 8,
      "end_col_offset": 78,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 195,
      "line_range": [
        195,
        196,
        197
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "197         ), \"Response data type is not Double as expected for correct withdraw\"\n198         assert math.isclose(\n199             response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3\n200         ), \"Withdraw result is not equal to deposit-withdraw for correct withdraw\"\n201 \n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 198,
      "line_range": [
        198,
        199,
        200
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "228         # assert\n229         assert (\n230             response is not None\n231         ), f\"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n232         assert (\n",
      "col_offset": 8,
      "end_col_offset": 120,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 229,
      "line_range": [
        229,
        230,
        231
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "231         ), f\"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n232         assert (\n233             response.code == exception_code\n234         ), f\"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n235         assert (\n",
      "col_offset": 8,
      "end_col_offset": 145,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 232,
      "line_range": [
        232,
        233,
        234
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "234         ), f\"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n235         assert (\n236             response.body is None\n237         ), f\"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}\"\n238 \n",
      "col_offset": 8,
      "end_col_offset": 117,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 235,
      "line_range": [
        235,
        236,
        237
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "249         # assert\n250         assert (\n251             response is not None\n252         ), \"Response is null for getBalance on not connected account\"\n253         assert (\n",
      "col_offset": 8,
      "end_col_offset": 69,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 250,
      "line_range": [
        250,
        251,
        252
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "252         ), \"Response is null for getBalance on not connected account\"\n253         assert (\n254             response.code == OperationResponse.CONNECTION_ERROR\n255         ), f\"Expected CONNECTION_ERROR but got Connection error in getBalance test\"\n256         assert (\n",
      "col_offset": 8,
      "end_col_offset": 83,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 253,
      "line_range": [
        253,
        254,
        255
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "255         ), f\"Expected CONNECTION_ERROR but got Connection error in getBalance test\"\n256         assert (\n257             response.body is None\n258         ), \"Response data body should be None when no dataSource initialized\"\n259 \n",
      "col_offset": 8,
      "end_col_offset": 77,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 256,
      "line_range": [
        256,
        257,
        258
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "278 \n279         assert response is not None, \"Response is null for correct getBalance\"\n280         assert (\n",
      "col_offset": 8,
      "end_col_offset": 78,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 279,
      "line_range": [
        279
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "279         assert response is not None, \"Response is null for correct getBalance\"\n280         assert (\n281             response.code == OperationResponse.SUCCEED\n282         ), \"Response code is not succeed for correct getBalance\"\n283         assert (\n",
      "col_offset": 8,
      "end_col_offset": 64,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 280,
      "line_range": [
        280,
        281,
        282
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "282         ), \"Response code is not succeed for correct getBalance\"\n283         assert (\n284             response.body is not None\n285         ), \"Response data is null where it needs to be not null for correct getBalance\"\n286         assert isinstance(\n",
      "col_offset": 8,
      "end_col_offset": 87,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 283,
      "line_range": [
        283,
        284,
        285
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "285         ), \"Response data is null where it needs to be not null for correct getBalance\"\n286         assert isinstance(\n287             response.body, float\n288         ), \"Response data have incorrect type for correct getBalance\"\n289         assert math.isclose(\n",
      "col_offset": 8,
      "end_col_offset": 69,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 286,
      "line_range": [
        286,
        287,
        288
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "288         ), \"Response data have incorrect type for correct getBalance\"\n289         assert math.isclose(\n290             response.body, init_balance, rel_tol=1e-3\n291         ), \"Response data is not equal to balance according to correct getBalance\"\n292 \n",
      "col_offset": 8,
      "end_col_offset": 82,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 289,
      "line_range": [
        289,
        290,
        291
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "320         # assert\n321         assert (\n322             response is not None\n323         ), f\"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}\"\n324         assert (\n",
      "col_offset": 8,
      "end_col_offset": 120,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 321,
      "line_range": [
        321,
        322,
        323
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "323         ), f\"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}\"\n324         assert (\n325             response.code == exception_code\n326         ), f\"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n327         assert (\n",
      "col_offset": 8,
      "end_col_offset": 147,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 324,
      "line_range": [
        324,
        325,
        326
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "326         ), f\"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n327         assert (\n328             response.body is None\n329         ), f\"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})\"\n330 \n",
      "col_offset": 8,
      "end_col_offset": 131,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 327,
      "line_range": [
        327,
        328,
        329
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "338         # assert\n339         assert (\n340             correct_login == account.get_login()\n341         ), \"account login is not equal to passed throw constructor\"\n",
      "col_offset": 8,
      "end_col_offset": 67,
      "filename": "tests\\ru\\hse\\client\\TestServerlessAccountModuleData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 339,
      "line_range": [
        339,
        340,
        341
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "20         correct_login = \"someLogin\"\n21         correct_password = \"somePassword\"\n22         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 21,
      "line_range": [
        21
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "35         # assert\n36         assert account is not None, \"Account is null after succeed login\"\n37         assert (\n",
      "col_offset": 8,
      "end_col_offset": 73,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 36,
      "line_range": [
        36
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "36         assert account is not None, \"Account is null after succeed login\"\n37         assert (\n38             account.active_session == session_id\n39         ), \"Active session incorrect after correct login\"\n40 \n",
      "col_offset": 8,
      "end_col_offset": 57,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 37,
      "line_range": [
        37,
        38,
        39
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "51         correct_login = \"someLogin\"\n52         correct_password = \"somePassword\"\n53         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 52,
      "line_range": [
        52
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "69         # assert\n70         assert (\n71             excinfo.value.response.code == exception_code\n72         ), \"Exception code is not relevant to server answer\"\n73 \n",
      "col_offset": 8,
      "end_col_offset": 60,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 70,
      "line_range": [
        70,
        71,
        72
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "76         correct_login = \"someLogin\"\n77         correct_password = \"somePassword\"\n78         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 77,
      "line_range": [
        77
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "99         # assert\n100         assert (\n101             a is not None\n102         ), \"Login - logout - login sequence needs to be succeed but it is not\"\n103 \n",
      "col_offset": 8,
      "end_col_offset": 78,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 100,
      "line_range": [
        100,
        101,
        102
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "106         correct_login = \"someLogin\"\n107         correct_password = \"somePassword\"\n108         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 107,
      "line_range": [
        107
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "129         exc = excinfo.value\n130         assert (\n131             exc.response.code == OperationResponse.ALREADY_LOGGED\n132         ), \"Logout failed after succeed local login\"\n133 \n",
      "col_offset": 8,
      "end_col_offset": 52,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 130,
      "line_range": [
        130,
        131,
        132
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "137         correct_login = \"someLogin\"\n138         correct_password = \"somePassword\"\n139         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 138,
      "line_range": [
        138
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "159         # assert\n160         assert (\n161             exc is not None\n162         ), \"server returned not logged logout is not resulted by non-empty exeption\"\n163         assert (\n",
      "col_offset": 8,
      "end_col_offset": 84,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 160,
      "line_range": [
        160,
        161,
        162
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "162         ), \"server returned not logged logout is not resulted by non-empty exeption\"\n163         assert (\n164             exc.response is not None\n165         ), \"server returned not logged logout causes null response\"\n166         assert (\n",
      "col_offset": 8,
      "end_col_offset": 67,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 163,
      "line_range": [
        163,
        164,
        165
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "165         ), \"server returned not logged logout causes null response\"\n166         assert (\n167             exc.response.code == OperationResponse.NOT_LOGGED\n168         ), \"server returned not logged logout causes non NOT LOGGER return code\"\n169 \n",
      "col_offset": 8,
      "end_col_offset": 80,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 166,
      "line_range": [
        166,
        167,
        168
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "172         correct_login = \"someLogin\"\n173         correct_password = \"somePassword\"\n174         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 173,
      "line_range": [
        173
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "185         exc = exc_info.value\n186         assert (\n187             exc is not None\n188         ), \"not logged logout is not resulted by non-empty exeption\"\n189         assert exc.response is not None, \"not logged logout causes null response\"\n",
      "col_offset": 8,
      "end_col_offset": 68,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 186,
      "line_range": [
        186,
        187,
        188
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "188         ), \"not logged logout is not resulted by non-empty exeption\"\n189         assert exc.response is not None, \"not logged logout causes null response\"\n190         assert (\n",
      "col_offset": 8,
      "end_col_offset": 81,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 189,
      "line_range": [
        189
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "189         assert exc.response is not None, \"not logged logout causes null response\"\n190         assert (\n191             exc.response.code == OperationResponse.NOT_LOGGED\n192         ), \"not logged logout causes non NOT LOGGER return code\"\n193 \n",
      "col_offset": 8,
      "end_col_offset": 64,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 190,
      "line_range": [
        190,
        191,
        192
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "196         correct_login = \"someLogin\"\n197         correct_password = \"somePassword\"\n198         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 197,
      "line_range": [
        197
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "215         # assert\n216         assert result is True, \"Logout not succeed but it tends to be so\"\n217 \n",
      "col_offset": 8,
      "end_col_offset": 73,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 216,
      "line_range": [
        216
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "227         correct_login = \"someLogin\"\n228         correct_password = \"somePassword\"\n229         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 228,
      "line_range": [
        228
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "248         exc = exc_info.value\n249         assert (\n250             exc.response is not None\n251         ), \"Exception responce object is null after incorrect login\"\n252         assert (\n",
      "col_offset": 8,
      "end_col_offset": 68,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 249,
      "line_range": [
        249,
        250,
        251
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "251         ), \"Exception responce object is null after incorrect login\"\n252         assert (\n253             exc.response.code == exception_code\n254         ), \"Exception code is not relevant to server answer\"\n255 \n",
      "col_offset": 8,
      "end_col_offset": 60,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 252,
      "line_range": [
        252,
        253,
        254
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "258         correct_login = \"someLogin\"\n259         correct_password = \"somePassword\"\n260         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 259,
      "line_range": [
        259
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "282         # assert\n283         assert (\n284             exc is not None\n285         ), \"second attempt logout is not resulted by non-empty exeption\"\n286         assert exc.response is not None, \"second attempt logout causes null response\"\n",
      "col_offset": 8,
      "end_col_offset": 72,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 283,
      "line_range": [
        283,
        284,
        285
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "285         ), \"second attempt logout is not resulted by non-empty exeption\"\n286         assert exc.response is not None, \"second attempt logout causes null response\"\n287         assert (\n",
      "col_offset": 8,
      "end_col_offset": 85,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 286,
      "line_range": [
        286
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "286         assert exc.response is not None, \"second attempt logout causes null response\"\n287         assert (\n288             exc.response.code == OperationResponse.NOT_LOGGED\n289         ), \"second attempt logout causes non NOT LOGGER return code\"\n",
      "col_offset": 8,
      "end_col_offset": 68,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationAuth.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 287,
      "line_range": [
        287,
        288,
        289
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "19         correct_login = \"someLogin\"\n20         correct_password = \"somePassword\"\n21         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 20,
      "line_range": [
        20
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "41         # assert (\u0441\u043e\u0445\u0440\u0430\u043d\u044f\u0435\u043c \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u044c\u043d\u044b\u0439 \u0442\u0435\u043a\u0441\u0442)\n42         assert start_balance == ret_balance, \"Start balance not equal to expected one\"\n43 \n",
      "col_offset": 8,
      "end_col_offset": 86,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 42,
      "line_range": [
        42
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "46         correct_login = \"someLogin\"\n47         correct_password = \"somePassword\"\n48         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 47,
      "line_range": [
        47
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "76         # assert (\u0441\u043e\u0445\u0440\u0430\u043d\u044f\u0435\u043c \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u044c\u043d\u044b\u0439 \u0442\u0435\u043a\u0441\u0442)\n77         assert (\n78             exc.response is not None\n79         ), \"Exception responce is null during incorrect getBalance\"\n80         assert (\n",
      "col_offset": 8,
      "end_col_offset": 67,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 77,
      "line_range": [
        77,
        78,
        79
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "79         ), \"Exception responce is null during incorrect getBalance\"\n80         assert (\n81             exc.response.code == OperationResponse.NOT_LOGGED\n82         ), \"Exception code is not relevant to server answer during incorrect getBalance\"\n83 \n",
      "col_offset": 8,
      "end_col_offset": 88,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 80,
      "line_range": [
        80,
        81,
        82
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "94         correct_login = \"someLogin\"\n95         correct_password = \"somePassword\"\n96         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 95,
      "line_range": [
        95
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "123         )  # \u0441\u043e\u0445\u0440\u0430\u043d\u044f\u0435\u043c \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u044c\u043d\u043e\u0435 \u0438\u043c\u044f \u043c\u0435\u0442\u043e\u0434\u0430 codeToErrorMessage \u043a\u0430\u043a \u0435\u0441\u0442\u044c\n124         assert (\n125             exc.response is not None\n126         ), f\"Exception responce is null during exceptio({error_message}) on getBalance\"\n127         assert (\n",
      "col_offset": 8,
      "end_col_offset": 87,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 124,
      "line_range": [
        124,
        125,
        126
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "126         ), f\"Exception responce is null during exceptio({error_message}) on getBalance\"\n127         assert (\n128             exc.response.code == exception_code\n129         ), f\"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance\"\n130 \n",
      "col_offset": 8,
      "end_col_offset": 108,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 127,
      "line_range": [
        127,
        128,
        129
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "133         correct_login = \"someLogin\"\n134         correct_password = \"somePassword\"\n135         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 134,
      "line_range": [
        134
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "153         # assert\n154         assert (\n155             ret_balance == delta_correct_deposit\n156         ), \"returned balance after correct deposit not equal to expected one\"\n157 \n",
      "col_offset": 8,
      "end_col_offset": 77,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 154,
      "line_range": [
        154,
        155,
        156
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "160         correct_login = \"someLogin\"\n161         correct_password = \"somePassword\"\n162         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 161,
      "line_range": [
        161
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "184         # assert\n185         assert (\n186             ret_balance == delta_correct_deposit\n187         ), \"getBalance after correct deposit not equal to expected one\"\n188 \n",
      "col_offset": 8,
      "end_col_offset": 71,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 185,
      "line_range": [
        185,
        186,
        187
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "191         correct_login = \"someLogin\"\n192         correct_password = \"somePassword\"\n193         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 192,
      "line_range": [
        192
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "222         # assert\n223         assert (\n224             exc.response is not None\n225         ), \"Exception responce is null for exception on incorrect deposit\"\n226         assert (\n",
      "col_offset": 8,
      "end_col_offset": 74,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 223,
      "line_range": [
        223,
        224,
        225
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "225         ), \"Exception responce is null for exception on incorrect deposit\"\n226         assert (\n227             exc.response.code == OperationResponse.NOT_LOGGED\n228         ), \"Exception code is not relevant to server answer for exception on incorrect deposit\"\n229 \n",
      "col_offset": 8,
      "end_col_offset": 95,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 226,
      "line_range": [
        226,
        227,
        228
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "232         correct_login = \"someLogin\"\n233         correct_password = \"somePassword\"\n234         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 233,
      "line_range": [
        233
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "270         # assert\n271         assert (\n272             start_balance == balance_after\n273         ), \"After not logged deposit balance was changed\"\n274 \n",
      "col_offset": 8,
      "end_col_offset": 57,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 271,
      "line_range": [
        271,
        272,
        273
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "285         correct_login = \"someLogin\"\n286         correct_password = \"somePassword\"\n287         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 286,
      "line_range": [
        286
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "307         # assert\n308         assert (\n309             exception_code == exc.response.code\n310         ), \"Exception code is not relevant to server answer\"\n311 \n",
      "col_offset": 8,
      "end_col_offset": 60,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 308,
      "line_range": [
        308,
        309,
        310
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "322         correct_login = \"someLogin\"\n323         correct_password = \"somePassword\"\n324         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 323,
      "line_range": [
        323
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "354         # assert\n355         assert (\n356             start_balance == balance_after_deposit\n357         ), \"After unsucceed not logged deposit balance was changed\"\n358 \n",
      "col_offset": 8,
      "end_col_offset": 67,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 355,
      "line_range": [
        355,
        356,
        357
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "361         correct_login = \"someLogin\"\n362         correct_password = \"somePassword\"\n363         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 362,
      "line_range": [
        362
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "384         # assert\n385         assert (\n386             exception.response is not None\n387         ), \"Response is null for no-money call of withdraw\"\n388         assert (\n",
      "col_offset": 8,
      "end_col_offset": 59,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 385,
      "line_range": [
        385,
        386,
        387
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "387         ), \"Response is null for no-money call of withdraw\"\n388         assert (\n389             exception.response.code == OperationResponse.NO_MONEY\n390         ), \"Return code is not NO MONEY for no-money call of withdraw\"\n391         assert (\n",
      "col_offset": 8,
      "end_col_offset": 70,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 388,
      "line_range": [
        388,
        389,
        390
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "390         ), \"Return code is not NO MONEY for no-money call of withdraw\"\n391         assert (\n392             exception.response.body == initial_balance\n393         ), \"Response body does not contain initial balance for no-money call of withdraw\"\n394 \n",
      "col_offset": 8,
      "end_col_offset": 89,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 391,
      "line_range": [
        391,
        392,
        393
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "397         correct_login = \"someLogin\"\n398         correct_password = \"somePassword\"\n399         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 398,
      "line_range": [
        398
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "422         # assert\n423         assert (\n424             actual_balance == deposit_amount - withdraw_amount\n425         ), \"Incorrect balance after successful withdraw\"\n426 \n",
      "col_offset": 8,
      "end_col_offset": 56,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 423,
      "line_range": [
        423,
        424,
        425
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "429         correct_login = \"someLogin\"\n430         correct_password = \"somePassword\"\n431         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 430,
      "line_range": [
        430
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "459         # assert (\u0441\u043e\u0445\u0440\u0430\u043d\u0451\u043d \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u044c\u043d\u044b\u0439 assert-\u0442\u0435\u043a\u0441\u0442)\n460         assert ret_balance == (\n461             delta_deposit - delta_withdraw\n462         ), \"getBalance after correct withdraw not equal to expected one\"\n463 \n",
      "col_offset": 8,
      "end_col_offset": 72,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 460,
      "line_range": [
        460,
        461,
        462
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "466         correct_login = \"someLogin\"\n467         correct_password = \"somePassword\"\n468         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 467,
      "line_range": [
        467
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "494         # assert\n495         assert (\n496             exc.response is not None\n497         ), 'Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw'\n498         assert (\n",
      "col_offset": 8,
      "end_col_offset": 140,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 495,
      "line_range": [
        495,
        496,
        497
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "497         ), 'Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw'\n498         assert (\n499             exc.response.code == OperationResponse.NOT_LOGGED\n500         ), 'Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw'\n501 \n",
      "col_offset": 8,
      "end_col_offset": 161,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 498,
      "line_range": [
        498,
        499,
        500
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "504         correct_login = \"someLogin\"\n505         correct_password = \"somePassword\"\n506         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 505,
      "line_range": [
        505
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "540         # assert\n541         assert (\n542             balance_after == start_balance\n543         ), \"After not logged withdraw balance was changed\"\n544 \n",
      "col_offset": 8,
      "end_col_offset": 58,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 541,
      "line_range": [
        541,
        542,
        543
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "555         correct_login = \"someLogin\"\n556         correct_password = \"somePassword\"\n557         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 556,
      "line_range": [
        556
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "578         # assert\n579         assert (\n580             exc.response is not None\n581         ), f\"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})\"\n582         assert (\n",
      "col_offset": 8,
      "end_col_offset": 130,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 579,
      "line_range": [
        579,
        580,
        581
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "581         ), f\"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})\"\n582         assert (\n583             exc.response.code == exception_code\n584         ), f\"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})\"\n585 \n",
      "col_offset": 8,
      "end_col_offset": 151,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 582,
      "line_range": [
        582,
        583,
        584
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "596         correct_login = \"someLogin\"\n597         correct_password = \"somePassword\"\n598         session_id = 1\n",
      "col_offset": 27,
      "end_col_offset": 41,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "MEDIUM",
      "issue_cwe": {
        "id": 259,
        "link": "https://cwe.mitre.org/data/definitions/259.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Possible hardcoded password: 'somePassword'",
      "line_number": 597,
      "line_range": [
        597
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html",
      "test_id": "B105",
      "test_name": "hardcoded_password_string"
    },
    {
      "code": "628         # assert\n629         assert (\n630             balance_after_withdraw == start_balance\n631         ), \"After not logged withdraw the balance was changed\"\n",
      "col_offset": 8,
      "end_col_offset": 62,
      "filename": "tests\\ru\\hse\\client\\TestServerlessClientIntegrationData.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 629,
      "line_range": [
        629,
        630,
        631
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "1 import subprocess\n2 from unittest.mock import Mock, patch\n3 \n",
      "col_offset": 0,
      "end_col_offset": 17,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 78,
        "link": "https://cwe.mitre.org/data/definitions/78.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Consider possible security implications associated with the subprocess module.",
      "line_number": 1,
      "line_range": [
        1
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess",
      "test_id": "B404",
      "test_name": "blacklist"
    },
    {
      "code": "15 def test_response_with_body_is_printable():\n16     assert str(R(R.SUCCEED, 1.5)) == \"SUCCEED[1.5]\"\n17 \n",
      "col_offset": 4,
      "end_col_offset": 51,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 16,
      "line_range": [
        16
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "24     account = manager.register(\"user\", \"test-value\")\n25     assert account is not None\n26     assert account.active_session == 0\n",
      "col_offset": 4,
      "end_col_offset": 30,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 25,
      "line_range": [
        25
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "25     assert account is not None\n26     assert account.active_session == 0\n27     assert manager.logout(account)\n",
      "col_offset": 4,
      "end_col_offset": 38,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 26,
      "line_range": [
        26
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "26     assert account.active_session == 0\n27     assert manager.logout(account)\n28     auth.logout.assert_called_once_with(\"user\", 0)\n",
      "col_offset": 4,
      "end_col_offset": 34,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 27,
      "line_range": [
        27
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "36     account.init_data_storage(storage)\n37     assert account.deposit(10.0).code == R.INCORRECT_SESSION\n38 \n",
      "col_offset": 4,
      "end_col_offset": 60,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 37,
      "line_range": [
        37
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "54         result = getattr(ApiClient(\"https://example.test\"), method)(*args)\n55         assert result.code == R.SUCCEED\n56         assert post.call_args.kwargs[\"timeout\"] == 10\n",
      "col_offset": 8,
      "end_col_offset": 39,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 55,
      "line_range": [
        55
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "55         assert result.code == R.SUCCEED\n56         assert post.call_args.kwargs[\"timeout\"] == 10\n57         assert post.call_args.kwargs.get(\"verify\", True) is True\n",
      "col_offset": 8,
      "end_col_offset": 53,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 56,
      "line_range": [
        56
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "56         assert post.call_args.kwargs[\"timeout\"] == 10\n57         assert post.call_args.kwargs.get(\"verify\", True) is True\n58 \n",
      "col_offset": 8,
      "end_col_offset": 64,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 57,
      "line_range": [
        57
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "64     ):\n65         assert (\n66             ApiClient(\"https://example.test\").withdraw(\"user\", 0, 1.0).code\n67             == R.CONNECTION_ERROR\n68         )\n69 \n",
      "col_offset": 8,
      "end_col_offset": 9,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 65,
      "line_range": [
        65,
        66,
        67,
        68
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "75         ApiClient(\"unused\").ping_server(\"localhost; echo unsafe\")\n76         assert popen.call_args.args[0][-1] == \"localhost; echo unsafe\"\n77         assert popen.call_args.kwargs[\"shell\"] is False\n",
      "col_offset": 8,
      "end_col_offset": 70,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 76,
      "line_range": [
        76
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "76         assert popen.call_args.args[0][-1] == \"localhost; echo unsafe\"\n77         assert popen.call_args.kwargs[\"shell\"] is False\n78 \n",
      "col_offset": 8,
      "end_col_offset": 55,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 77,
      "line_range": [
        77
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "93     with patch.object(client, \"ping_server\", return_value=context) as ping:\n94         assert client.ping(\"localhost\", 2)\n95         assert ping.call_count == 2\n",
      "col_offset": 8,
      "end_col_offset": 42,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 94,
      "line_range": [
        94
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    },
    {
      "code": "94         assert client.ping(\"localhost\", 2)\n95         assert ping.call_count == 2\n96         process.kill.assert_called_once()\n",
      "col_offset": 8,
      "end_col_offset": 35,
      "filename": "tests\\test_regressions.py",
      "issue_confidence": "HIGH",
      "issue_cwe": {
        "id": 703,
        "link": "https://cwe.mitre.org/data/definitions/703.html"
      },
      "issue_severity": "LOW",
      "issue_text": "Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.",
      "line_number": 95,
      "line_range": [
        95
      ],
      "more_info": "https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html",
      "test_id": "B101",
      "test_name": "assert_used"
    }
  ]
}[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None

```

Результат сверки с поштучно рассмотренными замечаниями: **успех**.

Сырые замечания tests не скрыты: `{'B404': 2, 'B603': 1, 'B101': 155, 'B105': 33}`. Обоснования: `reports/analysis.md`.

**Все обязательные проверки завершились с кодом 0.**
