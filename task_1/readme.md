# Task 1 – API для управления задачами

## Задание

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

## Структура `task_1`

- `main.py` – создание приложения FastAPI и подключение роутера задач.
- `api/tasks.py` – HTTP‑эндпоинты для задач.
- `schemas/tasks.py` – Pydantic‑модели задач и валидация `title`.
- `services/tasks.py` – класс `TaskService` с CRUD‑логикой и хранением задач в памяти.

## Запуск

Из корня проекта:

```bash
uvicorn task_1.main:app --reload
```

После запуска:
- Swagger‑документация: http://127.0.0.1:8000/docs
- Проверка: `GET /` → `{ "message": "Task management API is running" }`

## Как проверить работоспособность

1. Запустите приложение:
	 ```bash
	 uvicorn task_1.main:app --reload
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

