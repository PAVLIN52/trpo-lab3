from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse

app = FastAPI(
    title="ЛР3 ТРПО — Вариант 1",
    description="Сумма и произведение чисел от L до U",
    version="1.0.0",
)

MAX_ABS_VALUE = 1_000_000  # допустимые значения границ: от -1 000 000 до 1 000 000
MAX_COUNT = 100            # не больше 100 чисел в диапазоне


def error(code: str, message: str, details: dict | None = None) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={"error": {"code": code, "message": message, "details": details or {}}},
    )


def parse_int(name: str, value: str | None):
    """Возвращает (число, None) или (None, ответ с ошибкой)."""
    if value is None or value.strip() == "":
        return None, error("VALIDATION_ERROR", f"Не передан параметр {name}", {"field": name})
    try:
        number = int(value.strip())
    except ValueError:
        return None, error(
            "VALIDATION_ERROR",
            f"Параметр {name} должен быть целым числом",
            {"field": name, "value": value},
        )
    if abs(number) > MAX_ABS_VALUE:
        return None, error(
            "VALIDATION_ERROR",
            f"Параметр {name} должен быть от {-MAX_ABS_VALUE} до {MAX_ABS_VALUE}",
            {"field": name, "value": value},
        )
    return number, None


@app.get("/api/v1/range", summary="Сумма и произведение чисел от L до U")
def range_sum_product(
    l: str | None = Query(None, description="Нижняя граница диапазона L (целое число)"),
    u: str | None = Query(None, description="Верхняя граница диапазона U (целое число)"),
):
    low, err = parse_int("l", l)
    if err:
        return err
    high, err = parse_int("u", u)
    if err:
        return err

    if low > high:
        return error(
            "INVALID_RANGE",
            "Нижняя граница L не может быть больше верхней границы U",
            {"l": low, "u": high},
        )

    count = high - low + 1
    if count > MAX_COUNT:
        return error(
            "RANGE_TOO_LARGE",
            f"В диапазоне не может быть больше {MAX_COUNT} чисел",
            {"count": count, "max": MAX_COUNT},
        )

    total = 0
    product = 1
    for number in range(low, high + 1):
        total += number
        product *= number

    # вывод результата на экран сервера
    print(f"L = {low}, U = {high}: сумма = {total}, произведение = {product}")

    return {
        "data": {
            "l": low,
            "u": high,
            "count": count,
            "sum": total,
            "product": str(product),
        }
    }
