# Task 1 – API для управления задачами

## Задание (базовая версия)

Реализовать API для задач:
- создание задачи (`POST /tasks`)
- получение всех задач (`GET /tasks`)
- получение задачи по id (`GET /tasks/{task_id}`)
- изменение задачи (`PUT /tasks/{task_id}`)
- удаление задачи (`DELETE /tasks/{task_id}`)

Требования:
- использовать Pydantic‑схемы (`TaskCreate`, `TaskUpdate`, `Task`)
- добавить доп. проверку хотя бы на одно поле (у нас – поле `title`: длина 3–100, нельзя только пробелы)
- отделить слои приложения (api / schemas / services)

Данные хранятся в памяти (список Python), без БД.

## Структура базовой версии `task_1`

- `main.py` – создание приложения FastAPI и подключение роутера задач.
- `api/tasks.py` – HTTP‑эндпоинты для задач.
- `schemas/tasks.py` – Pydantic‑модели задач и валидация `title`.
- `services/tasks.py` – класс `TaskService` с CRUD‑логикой и хранением задач в памяти.

## Запуск базовой версии

Из корня проекта:

```bash
uvicorn task_2.main:app --reload
```

После запуска:
- Swagger‑документация: http://127.0.0.1:8000/docs
- Проверка: `GET /` → `{ "message": "Task management API is running" }`

## Как проверить базовую версию

1. Запустите приложение:
	 ```bash
	 uvicorn task_2.main:app --reload
	 ```
2. Откройте Swagger‑документацию в браузере: `http://127.0.0.1:8000/docs`.
3. В Swagger выполните `POST /tasks`:
	 - Нажмите **Try it out**.
	 - Введите тело запроса, например:
		 ```json
		 {
			 "title": "Test task",
			 "description": "My first task",
			 "is_done": false
		 }
		 ```
	 - Нажмите **Execute** и убедитесь, что статус `201` и в ответе есть поле `id`.
4. Выполните `GET /tasks` и проверьте, что в списке есть созданная задача.
5. Выполните `GET /tasks/{task_id}` с тем `id`, который вернулся при создании, и убедитесь, что задача возвращается.
6. Выполните `PUT /tasks/{task_id}` и измените, например, `is_done` на `true`. Проверьте, что в ответе `is_done` стал `true`.
7. Выполните `DELETE /tasks/{task_id}` и убедитесь, что статус `204`. Повторный `GET /tasks/{task_id}` для этого id должен вернуть `404 Task not found`.

---

# Task 2 – Расширенный менеджер задач (БД + аутентификация)

## Новое задание

Расширить функционал менеджера задач из `task_1`:

- Подключить БД через SQLAlchemy.
- Ввести аутентификацию пользователей:
	- регистрация: `POST /auth/register`
	- логин: `POST /auth/login`
- Использовать паттерн Repository для работы с БД.
- Защитить эндпоинты задач так, чтобы доступ к ним был только у аутентифицированных пользователей.


## Зависимости

В [pyproject.toml](../pyproject.toml) для Task 2 добавлены пакеты:

- `sqlalchemy`
- `pydantic-settings`
- `python-jose[cryptography]`
- `passlib[argon2]`

После активации виртуального окружения их можно доустановить при необходимости:

```bash
cd /home/andrey/backend_practice
source .venv/bin/activate
pip install "sqlalchemy>=2.0.0" "pydantic-settings>=2.0.0" "python-jose[cryptography]~=3.3.0" "passlib[argon2]>=1.7.4"
```

## Настройка окружения для Task 2

Создайте файл `.env` в корне проекта с настройками для модуля `task_1`, например (SQLite):

```env
TASK1_DB_URL=sqlite:///./task1.db
TASK1_SECRET_KEY=super-secret-key-change-me
```

При первом запуске FastAPI создаст файл `task1.db` и необходимые таблицы.

## Запуск расширенной версии

Команда запуска та же (используется обновленный `task_1`):

```bash
uvicorn task_2.main:app --reload
```

После старта доступны:
- Swagger‑документация: http://127.0.0.1:8000/docs
- Эндпоинты аутентификации: `/auth/register`, `/auth/login`
- Защищенные эндпоинты задач: `/tasks`, `/tasks/{task_id}`

## Как проверить расширенную версию

1. Убедитесь, что `.env` создан и БД доступна.
2. Запустите приложение:

	 ```bash
	 uvicorn task_2.main:app --reload
	 ```

3. Откройте Swagger: `http://127.0.0.1:8000/docs`.

4. Зарегистрируйте пользователя через `POST /auth/register`:

	 ```json
	 {
		 "username": "testuser",
		 "email": "test@example.com",
		 "password": "password123"
	 }
	 ```

5. Выполните логин через `POST /auth/login` с теми же `username` и `password`.
	 - В ответе вернется `access_token`.
	 - Клиент (Swagger/браузер) сохранит cookie `access_token`.

6. Теперь выполните любые операции с задачами (`/tasks`):
	 - `POST /tasks` – создать задачу.
	 - `GET /tasks` – получить список.
	 - `GET /tasks/{task_id}` – получить задачу по id.
	 - `PUT /tasks/{task_id}` – изменить задачу.
	 - `DELETE /tasks/{task_id}` – удалить задачу.

	 Без валидного токена (cookie `access_token`) запросы к задачам будут возвращать 401 Unauthorized.


