# Результаты проверок

Запуск: clean-review-december-9
Дата (UTC): 2026-12-08T23:05:51.603514+00:00
Коммит: `not committed`

## Результаты

| Проверка | Статус | Код |
|---|---|---|
| 01-black | PASS | 0 |
| 02-flake8 | PASS | 0 |
| 03-complexity | PASS | 0 |
| 04-pyrefly | PASS | 0 |
| 05-vulture | PASS | 0 |
| 06-bandit | PASS | 0 |
| 07-pytest | PASS | 0 |
| 08-tests-analysis | PASS | 0 |

## Версии инструментов и проверенные файлы

````json
{
  "label": "clean-review-december-9",
  "started_utc": "2026-12-08T23:05:51.603514+00:00",
  "revision": "not committed",
  "python": "3.12.14 (main, Aug 25 2026, 13:50:22) [Clang 22.1.3 ]",
  "versions": {
    "black": "25.1.0",
    "flake8": "7.2.0",
    "flake8-cognitive-complexity": "0.1.0",
    "pyrefly": "0.43.1",
    "vulture": "2.14",
    "bandit": "1.8.6",
    "pytest": "8.1.1",
    "requests": "2.32.5",
    "javaobj-py3": "0.4.4"
  },
  "checked_source_sha256": {
    ".flake8": "c9727c83796e114d952ae7cca8f507a3ef14977f60a97d4971ac26eced53a4d6",
    ".github/workflows/static-analysis.yml": "f1cf297d947846ebf8df4131097bfccc011ba5e6bd1e798d289957026b60cbde",
    "pyproject.toml": "b0a095bca803d0c0df09f0ee88702b6e4314e2e752a46cbbe0e4435289ca2e84",
    "pyrefly.toml": "07cc8aa135762fd744a87df92a53473c4c9a3714b29e481a78ad5e77abca8e4e",
    "pytest.ini": "269b3ae438e51e00eeed61dece12c0c6ca22fb70faff89319d15db71eeef39de",
    "requirements-lock.txt": "87b4e61901989f5825be88b635a9fdc4378d34100316d2ff1e69bb283186df96",
    "scripts/audit_tests.py": "32346a75bf45312407bc31a937748e8003bc361c29eceaf05c78c08532b0114f",
    "scripts/ci.py": "6c2ec3a165f274ed68d77a88d3c8cf757d05015b31ad9be2e0ae68a5c0225e3d",
    "scripts/package.py": "be3779344f29c3857f61392bee89925bd966d8c1119cb7a7d1b5ff06de2e7eef",
    "scripts/publish_report.py": "c5e6e0f6fb2885b734cb8aac01eaf07eb17ee90141f41eb82ce2c652d5717798",
    "scripts/verify_integrity.py": "af544c4d7fd31e7b423c2d95d6c77b469d9ce4657047f5bb5dfe74b158bd9320",
    "src/ru/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "src/ru/hse/Account.py": "9b5377870936c8c2c6b5fa691703e8094d91ed3264454c241839d060ec350370",
    "src/ru/hse/IAccountDataSource.py": "82ac8ef4f9ade387c4e577345c5447b76f815343f5446e6441e0e8614512601b",
    "src/ru/hse/IAuthorizationSource.py": "9f18297cc70567613563140efd2e2cd937649a9926f275353b0c2e5d6f82ee32",
    "src/ru/hse/OperationException.py": "67a8a24783a4139b796aef5cbb730b3c77c08b34edfad4b9f7c1b6b1e68ba010",
    "src/ru/hse/OperationResponse.py": "3f731952cca19386907b706c5eb843a35d63a5e18e68a887d5d6eaba0cb3f9ac",
    "src/ru/hse/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "src/ru/hse/client/AccountManager.py": "e9ccdd4a7e424d77ce0778b8baaae1362880afa268a4869cb6e36e49c97e33bb",
    "src/ru/hse/client/ApiClient.py": "375d0506843122196e33e33281c4aac587a057763ba124dc547fbb32eece509b",
    "src/ru/hse/client/Client.py": "628a5cabee99297025396e6958e7ebdefd803f993ff6c2772080c43fa421079d",
    "src/ru/hse/client/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "tests/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "tests/ru/hse/client/TestServerClientSystem.py": "2aaf016dc9abb377fe68f0d01c05497da0b3be6d5ddd8a4e49692531f2bc21d7",
    "tests/ru/hse/client/TestServerlessAccountManagerAuth.py": "0ae26ab8ddc5e227e921b7b500cb41256a4426fe2b3699906c94ab940dd6c9cc",
    "tests/ru/hse/client/TestServerlessAccountModuleData.py": "45592dd9f5e5899c1e6488c14a910f4e2b604acb6e89deebead5959c03ac2c94",
    "tests/ru/hse/client/TestServerlessClientIntegrationAuth.py": "11aa185b399faa0ede165ddfe99179b9c514a021d301fdcdf2bf60f51503a029",
    "tests/ru/hse/client/TestServerlessClientIntegrationData.py": "1afb07069c6d6e344436eaa350f3585b276f2db8eb740d0acb411b353ffbe07e",
    "tests/support/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "tests/support/server.py": "b9d332ace6ca376de8039505c601c166624b32f5cd9989edb9103920f033b127",
    "tests/test_ci_runner.py": "da7d24544aaf0fb21da6d9dc041fccef2c2ae51426aa039d455b6106ddc92c20",
    "tests/test_regressions.py": "0fe4d62e5aa897d9f02ce238f6ce64c761fa396d342e7fc2993a4fa87bb8aa45",
    "tests/test_server_lifecycle.py": "5da1f5618d697869a0cc2a1beb45ab15ab30e73be7b4afbeb3b6b711ff7b487a",
    "vulture_tests_whitelist.py": "e3f168b14f0af91f33c32e2e8db338fea489b1340f5d600241b72a2522393746",
    "vulture_whitelist.py": "7991f2a0656a535c1eac3618f97d01d34108b7e228be04f3720dd387c753ef46"
  },
  "java": {
    "returncode": 0,
    "output": "openjdk version \"17.0.20.1\" 2026-08-18\nOpenJDK Runtime Environment Temurin-17.0.20.1+1 (build 17.0.20.1+1)\nOpenJDK 64-Bit Server VM Temurin-17.0.20.1+1 (build 17.0.20.1+1, mixed mode)\n"
  }
}
````

## 01-black

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "black", "--check", "--diff", "src", "tests", "scripts", "vulture_whitelist.py", "vulture_tests_whitelist.py"]

Статус: PASS; код: 0

````text
All done! ✨ 🍰 ✨
29 files would be left unchanged.

````

## 02-flake8

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "flake8", "src", "--extend-ignore=CCR001"]

Статус: PASS; код: 0

````text

````

## 03-complexity

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"]

Статус: PASS; код: 0

````text

````

## 04-pyrefly

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "pyrefly", "check", "--config", "pyrefly.toml", "--python-interpreter-path", "/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python"]

Статус: PASS; код: 0

````text
 INFO Checking project configured at `/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/pyrefly.toml`
 INFO 0 errors

````

## 05-vulture

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "vulture", "src", "vulture_whitelist.py"]

Статус: PASS; код: 0

````text

````

## 06-bandit

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "bandit", "-r", "src"]

Статус: PASS; код: 0

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-08 23:06:19.311532

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 553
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

````

## 07-pytest

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "-m", "pytest", "-q", "--junitxml", "/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/output/ci/pytest.xml"]

Статус: PASS; код: 0

````text
........................................................................ [ 57%]
.....................................................                    [100%]
- generated xml file: /Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/output/ci/pytest.xml -
125 passed in 11.21s

````

## 08-tests-analysis

Команда: ["/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/.venv/bin/python", "scripts/audit_tests.py", "--output", "/Users/julia/HSE/ОКТ/дз 6/clean-review-2026-12-09/task6_project/output/ci/tests-analysis"]

Статус: PASS; код: 0

````text
Vulture: raw=3, reviewed=0; Bandit: raw=1, reviewed=234, unexpected=0

````
