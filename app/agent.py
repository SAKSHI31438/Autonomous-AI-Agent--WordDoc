from datetime import datetime

from app.doc_generator import generate_word_document
from app.executor import execute_plan
from app.planner import create_plan
from app.reflection import review_document


def run_agent(user_request: str):
    """
    Main AI Agent Orchestrator.
    """

    plan = create_plan(user_request)

    execution_log = []

    for task in plan:

        execution_log.append(

            {

                "step": task["step"],

                "task": task["task"],

                "status": "completed",

                "timestamp": datetime.now().strftime(
                    "%H:%M:%S"
                )

            }

        )

    markdown = execute_plan(
        user_request,
        plan
    )

    review = review_document(
        user_request,
        markdown
    )

    filepath = generate_word_document(
        markdown
    )

    return {

        "status": "success",

        "plan": plan,

        "execution_log": execution_log,

        "review": review,

        "document_path": filepath

    }