# Лабораторна робота №1

Вебзастосунок на Flask із системними ендпоінтами перевірки стану, запуском через Docker Compose та CI на GitHub Actions.

> *У похмурій темряві далекого майбутнього є лише ~~війна~~ `200 OK`.*

## Запуск через Docker Compose

> Ритуал пробудження духа машини. Священні мастила та ладан не обов'язкові, але Адептус Механікус радить.

Потрібні [Git](https://git-scm.com/) та [Docker](https://docs.docker.com/get-docker/) із Compose v2 (входить до Docker Desktop). Python встановлювати не потрібно.

1. Клонуйте репозиторій і перейдіть до його кореня:

   ```bash
   git clone <URL репозиторію>
   cd <тека репозиторію>
   ```

2. Зберіть образ і запустіть контейнер. Команда завершиться, коли сервіс почне відповідати:

   ```bash
   docker compose up --build --detach --wait
   ```

3. Перевірте ендпоінти в браузері або через `curl` (у PowerShell пишіть `curl.exe`):

   ```bash
   curl http://localhost:8080/healthz/live
   curl http://localhost:8080/healthz/ready
   ```

Стан контейнера показує `docker compose ps`, логи — `docker compose logs -f`. Зупинити й видалити контейнер (локальний Екстермінатус):

```bash
docker compose down
```

### Якщо порт 8080 зайнятий

Порт захопили ксеноси. Відступ на іншу позицію Кодекс Астартес дозволяє.

Створіть у корені файл `.env` з іншим портом і повторіть крок 2:

```
APP_PORT=8081
```

Тоді застосунок буде доступний на `http://localhost:8081`.

## API

> Liveness питає: «Чи живий дух машини?» Readiness питає: «Чи готовий він служити Імператору?»

| Ендпоінт | Призначення | Відповідь |
| --- | --- | --- |
| `GET /healthz/live` | Liveness: процес працює. Якщо відповіді немає, контейнер слід перезапустити | `200 OK` |
| `GET /healthz/ready` | Readiness: сервіс готовий приймати трафік | `200 OK` |

`/healthz/live`:

```json
{
  "status": "alive",
  "timestamp": "2026-01-01T12:00:00.000000+00:00"
}
```

`/healthz/ready`:

```json
{
  "status": "ready",
  "database": "not_connected_yet",
  "timestamp": "2026-01-01T12:00:00.000000+00:00"
}
```

Бази даних у цій роботі ще немає, тому `/healthz/ready` завжди повертає `200`. Астропат ще не встановив зв'язок.

## Локальна розробка

Потрібен Python 3.13.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt

python -m app.views            # запуск на http://localhost:8080
ruff check .                   # лінтер
ruff format --check .          # перевірка форматування
pytest                         # тести
```

## Залежності

> Версії зафіксовані, як у стандартних шаблонних конструкціях (СШК): самовільні зміни — це техноєресь.

Прямі залежності записані в `requirements.in` та `requirements-dev.in`. Точні версії всіх пакетів із хешами зафіксовані у `requirements.txt` та `requirements-dev.txt`, які генерує [pip-tools](https://pip-tools.readthedocs.io/). Після зміни `.in`-файлів оновіть їх на Python 3.13:

```bash
pip install pip-tools
pip-compile --strip-extras --generate-hashes requirements.in
pip-compile --strip-extras --generate-hashes requirements-dev.in
```

## CI

> Інквізиція перевіряє кожен коміт. Невинних немає, є лише ті, хто ще не запускав `ruff`.

Workflow [`.github/workflows/ci.yml`](.github/workflows/ci.yml) запускається при кожному `push` або `pull_request` у `main` чи `master`. Він виконує лінтинг і тести, перевіряє конфігурацію Compose, збирає Docker-образ, запускає контейнер та звертається до обох ендпоінтів.

---

*Хвала Омніссії! Лише у смерті закінчується обов'язок, а в контейнера з `restart: unless-stopped` — лише після `docker compose down`.*
