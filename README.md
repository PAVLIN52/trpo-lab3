# ЛР3 по ТРПО — Вариант 1

Абрамчук П. Г., гр. 2520.

Сервер принимает границы диапазона L и U, считает сумму и произведение всех целых чисел от L до U, выводит результат в консоль и возвращает его клиенту. Вместо клиента используется Swagger.

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Swagger: http://127.0.0.1:8000/docs

## Пример

`GET /api/v1/range?l=1&u=5`

```json
{"data": {"l": 1, "u": 5, "count": 5, "sum": 15, "product": "120"}}
```
