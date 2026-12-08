# Домашнее задание 6. Статический анализ и CI

Репозиторий: https://github.com/Yakomissarova/hse-okt-task6

В проекте исправлен банковский клиент и настроены проверки из задания. Подробное объяснение изменений находится в `docs/report.md`, результаты повторной проверки в `docs/verification.md`.

## Как запустить

Нужны Python 3.12 и Java 17. Java должна быть доступна через `PATH` или `JAVA_HOME`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python scripts/verify_integrity.py
python scripts/ci.py --label local --output output/ci
```

В Windows окружение активируется командой `.venv\Scripts\activate`. Вызов `ping` рассчитан на Linux и macOS, как в исходном проекте. Тесты этого метода подменяют запуск процесса моком.

Проверки идут в порядке black, flake8, когнитивная сложность, pyrefly, vulture, bandit, pytest. После этого отдельно проверяется папка `tests`.

Для системных тестов автоматически запускается Java-сервер на порту 7000. Он работает во временной папке и останавливается после тестов. Порт должен быть свободен. Если задан `SERVER_URL`, используется указанный сервер; тесты его не останавливают.

Только тесты без настоящего сервера:

```bash
python -m pytest -q --ignore=tests/ru/hse/client/TestServerClientSystem.py
```

## Где лежат отчёты

| Путь | Содержимое |
|---|---|
| `output/ci/report.md` | Отчёт последнего запуска |
| `output/ci/results.json` | Команды, коды возврата, версии и хеши файлов |
| `output/ci/pytest.xml` | Результаты pytest |
| `output/ci/tests-analysis/` | Проверка тестов инструментами vulture и bandit |
| `docs/report.md` | Разбор исправлений |
| `docs/verification.md` | Повторная проверка кода и архива |
| `docs/evidence/baseline/` | Вывод до исправлений |
| `docs/evidence/final/` | Сохранённый полный запуск |
| `docs/evidence/clean/` | Запуск на распакованном архиве |
| `docs/evidence/changes.diff` | Изменения выданных файлов |
| `docs/evidence/original-source.zip` | Исходные тексты задания |

В `docs/evidence/` также находятся хеши серверных JAR, сравнение исходных тестов и проверка обработки кодов ответа.

## GitHub Actions

Workflow `.github/workflows/static-analysis.yml` запускается на push, pull_request и вручную. Он устанавливает зависимости, проверяет файлы сервера и запускает всю цепочку. При ошибке следующие проверки не выполняются.

Markdown-отчёт публикуется в Summary. Полные результаты загружаются в artifact `static-analysis-report`. Шаги с `always()` нужны для сохранения вывода после ошибки.

## Файлы сервера

Исходный `Task 6.zip` был обрезан. Все 36 сохранившихся JAR совпали с комплектом ДЗ 3, поэтому недостающие файлы восстановлены из него. В проекте 66 JAR. Их список и хеши записаны в `docs/evidence/input-integrity.json`. Команда `python scripts/verify_integrity.py` проверяет комплект.

## Сборка архива

```bash
python scripts/package.py
```

Рядом с папкой проекта появится `task6_komissarova.zip`. В него включаются код, тесты, сервер, настройки, workflow, отчёты и `GitHubURL.txt`. Окружение, кэш и временные файлы исключаются. В архив добавляется `SHA256SUMS.txt`.
