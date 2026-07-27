# 🚀 Инструкции по установке и запуску

## Системные требования

- **OS:** Linux, macOS, Windows 10+
- **Python:** 3.9+
- **Node.js:** 16+
- **PostgreSQL:** 12+ с расширением PostGIS
- **Redis:** 6.0+
- **Docker & Docker Compose:** (опционально, но рекомендуется)

## Вариант 1: Быстрый старт с Docker Compose (рекомендуется)

### Шаг 1: Клонировать репозиторий
```bash
git clone https://github.com/Chichmarin12345/objects-moscow-pro.git
cd objects-moscow-pro
```

### Шаг 2: Создать файл .env
```bash
cp .env.example .env
```

Отредактировать `.env` файл с вашими данными (API ключи, пароли и т.д.)

### Шаг 3: Запустить через Docker Compose
```bash
docker-compose up --build
```

Это автоматически запустит:
- PostgreSQL с PostGIS
- Redis
- FastAPI бэкенд (порт 8000)
- React фронтенд (порт 3000)
- Celery worker для фоновых задач
- Celery Beat для расписания

### Шаг 4: Инициализировать БД

В новом терминале:
```bash
docker-compose exec backend alembic upgrade head
```

### Шаг 5: Открыть приложение
```
http://localhost:3000
```

---

## Вариант 2: Локальная установка (для разработки)

### Шаг 1: Установить PostgreSQL с PostGIS

**На macOS (через Homebrew):**
```bash
brew install postgresql postgis
brew services start postgresql
```

**На Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib postgis
sudo systemctl start postgresql
```

**На Windows:**
Загрузить и установить из [postgresql.org](https://www.postgresql.org/download/windows/)

### Шаг 2: Установить Redis

**На macOS:**
```bash
brew install redis
brew services start redis
```

**На Linux:**
```bash
sudo apt install redis-server
sudo systemctl start redis-server
```

**На Windows:**
Загрузить с [redis.io](https://redis.io/download)

### Шаг 3: Клонировать репозиторий
```bash
git clone https://github.com/Chichmarin12345/objects-moscow-pro.git
cd objects-moscow-pro
```

### Шаг 4: Установить зависимости бэкенда

```bash
cd backend
python3 -m venv venv

# На Linux/macOS:
source venv/bin/activate

# На Windows:
venv\Scripts\activate

pip install -r requirements.txt
```

### Шаг 5: Настроить переменные окружения

```bash
cp .env.example .env
```

Отредактировать `.env`:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/objects_moscow_pro
REDIS_URL=redis://localhost:6379/0
DEBUG=True
```

### Шаг 6: Создать БД и применить миграции

```bash
# Создать БД
createdb -U postgres objects_moscow_pro

# Применить миграции
alembic upgrade head
```

### Шаг 7: Запустить бэкенд

```bash
# Убедиться, что активирован venv
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Бэкенд будет доступен: `http://localhost:8000`
API документация: `http://localhost:8000/docs`

### Шаг 8: Установить и запустить фронтенд

В новом терминале:
```bash
cd frontend
npm install
npm run dev
```

Фронтенд будет доступен: `http://localhost:3000`

---

## Шаг 9: Запустить Celery (для фоновых задач)

### Celery Worker (в отдельном терминале):
```bash
cd backend
source venv/bin/activate
celery -A app.celery worker -l info
```

### Celery Beat (в еще одном терминале):
```bash
cd backend
source venv/bin/activate
celery -A app.celery beat -l info
```

---

## Проверка установки

### 1. Проверить бэкенд
```bash
curl http://localhost:8000/health
```

Ожидаемый ответ:
```json
{"status": "ok"}
```

### 2. Проверить фронтенд
```bash
curl http://localhost:3000
```

### 3. Проверить БД
```bash
psql -U postgres -d objects_moscow_pro -c "SELECT version();"
```

### 4. Проверить Redis
```bash
redis-cli ping
# Ожидаемый ответ: PONG
```

---

## Инициализация данных

### Загрузить тестовые данные
```bash
cd backend
python3 scripts/load_sample_data.py
```

### Или импортировать из CSV
```bash
python3 scripts/import_csv.py --file data/objects.csv
```

---

## Остановка сервисов

### Если использовали Docker Compose:
```bash
docker-compose down
```

### Если локальная установка:
```bash
# Остановить бэкенд: Ctrl+C
# Остановить фронтенд: Ctrl+C
# Остановить Celery: Ctrl+C

# Остановить Redis (macOS):
brew services stop redis

# Остановить PostgreSQL (macOS):
brew services stop postgresql
```

---

## Решение проблем

### Ошибка: "postgres не найден"
```bash
# На Linux, добавить в PATH:
export PATH="/usr/lib/postgresql/*/bin:$PATH"
```

### Ошибка: "Connection refused" для БД
```bash
# Проверить статус PostgreSQL
pg_isready

# Перезагрузить PostgreSQL
sudo systemctl restart postgresql  # Linux
brew services restart postgresql  # macOS
```

### Ошибка: CORS при запросе с фронтенда
Проверить `.env`:
```env
ALLOWED_ORIGINS=http://localhost:3000
```

### Очистить все данные и пересоздать БД
```bash
dropdb -U postgres objects_moscow_pro
createdb -U postgres objects_moscow_pro
alembic upgrade head
```

---

## 📚 Следующие шаги

1. Прочитать [API документацию](API.md)
2. Изучить [схему БД](DATABASE.md)
3. Посмотреть примеры в `backend/examples/`
4. Запустить тесты: `pytest` (бэкенд), `npm test` (фронтенд)

---

## 🤝 Нужна помощь?

Откройте issue в репозитории: https://github.com/Chichmarin12345/objects-moscow-pro/issues
