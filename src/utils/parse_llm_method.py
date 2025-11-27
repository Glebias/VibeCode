import json


def parse_llm_response(response_text: str) -> dict:
    try:
        # Парсим JSON
        print("Вохд парсеру")
        print(response_text)
        data = json.loads(response_text)
        print("Выход парсера")
        print(data)
        return {
            "success": True,
            "method": data.get("method"),
            "data": ''.join(data.get("data")),
        }

    except Exception:
        return {"success": False, "error": "Ошибка при парсинге"}
