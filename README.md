# Task 6 — статический анализ и CI

Репозиторий: https://github.com/JFero/okit_hw6

## Запуск

Требуются Python 3.12 и JDK 25+ (`java` в PATH).

```shell
python -m pip install -r requirements-dev.txt
python tools/check.py
```

Проверки идут строго последовательно: Black, flake8, когнитивная сложность ≤ 7,
Pyrefly, Vulture, Bandit, pytest. Системные тесты сами запускают и останавливают
сервер из `server/`. Порт 7000 должен быть свободен. Переменную SERVER_URL можно
задать только для намеренного использования собственного внешнего тестового сервера.

Workflow `.github/workflows/static-analysis.yml` запускается на push/pull_request.
После успеха откройте Actions → Static analysis → успешный запуск →
artifact `static-analysis-report`. Вывод также опубликован в Job Summary.

## Материалы сдачи

- `GitHubURL.txt` — ссылка на публичный репозиторий.
- `reports/analysis.md` — аналитический отчёт и обоснования всех исключений.
- `reports/after/factual.md` — фактический отчёт локального запуска; CI генерирует свой.
- `reports/before/` — исходные диагностики и архив исходников.
- `reports/changes.diff` — изменения кода и тестов.
- `config/reviewed-test-findings.json` — адресный перечень разобранных замечаний Bandit tests.

Оба whitelist предназначены только для Vulture и не импортируются приложением.
Безусловных подавлений ошибок в CI нет. Новый результат аудита tests требует
разбора, а не автоматического обновления списка рассмотренных замечаний.
