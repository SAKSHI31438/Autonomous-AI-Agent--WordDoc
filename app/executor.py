from app.llm import generate_response
from app.prompts import EXECUTOR_PROMPT


def execute_plan(user_request: str, plan: list) -> str:
    """
    Generates the final business document
    by following the execution plan.
    """

    formatted_plan = ""

    for item in plan:
        formatted_plan += f"{item['step']}. {item['task']}\n"

    prompt = EXECUTOR_PROMPT.format(
        request=user_request,
        plan=formatted_plan
    )

    return generate_response(prompt)