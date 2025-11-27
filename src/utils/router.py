import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.reveiw_agent.exam_agent import Main_revier
from src.utils.global_revier import revier_dict
from src.utils.parse_llm_method import parse_llm_response

from .code_executor import execute_python_code
from .user_schemas import StartChat

router = APIRouter(tags=["code"])

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class CodeExecutionRequest(BaseModel):
    code: str
    timeout: int = 30


@router.post("/execute")
async def execute_code(request: CodeExecutionRequest) -> dict:
    """Выполнение Python кода в изолированной среде"""
    try:
        result = execute_python_code(request.code, request.timeout)
        return {
            "success": result["success"],
            "output": result["output"],
            "error": result["error"],
            "container_id": result["container_id"],
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Execution failed: {str(e)}")


@router.post("/start_chat")
async def start_chat(request: StartChat) -> str:
    try:
        logger.debug(f"Starting chat with data: {request}")

        revier = Main_revier(
            candidate_name=request.fullName,
            vacancy_tasks=request.questions,
            position=request.title,
            number_of_tasks=request.num_of_tasks,
        )
        responce = revier.start_review()
        revier_dict["revier"] = revier

        logger.debug(f"Chat started successfully: {responce}")
        return responce

    except Exception as e:
        logger.error(f"Error in start_chat: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to start chat: {str(e)}")


@router.post("/receive_message")
async def receive_message(user_message: str) -> str:

    if revier_dict["revier"] is None:
        raise HTTPException(
            status_code=400, detail="Сначала начните собеседование через /start_chat"
        )

    while True:
        responce = revier_dict["revier"].decide_next_step(user_message=user_message)
        resp = parse_llm_response(responce)

        if resp["success"]:
            print(resp)
            method = resp["method"]
            method_func = getattr(revier_dict["revier"], method)

            data = resp["data"]

            if data == []:
                responce = method_func()
            elif data != []:
                data_m = ''.join(data)
                print(f"Вывожу данные которые подаются в иетод: {data_m}")
                responce = method_func(data_m)
                print(f"Вывожу данные вышли из метода: {responce}")
                print(responce)

            if method == "send_message":
                return responce[0]

        else:
            raise ValueError("Ошибка при парсинге")
