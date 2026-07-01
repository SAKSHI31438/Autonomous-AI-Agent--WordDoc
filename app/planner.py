import json

from app.llm import generate_response

from app.prompts import PLANNER_PROMPT


def create_plan(user_request: str):

    prompt = PLANNER_PROMPT.replace("{request}", user_request)

    for attempt in range(2):

        response = generate_response(prompt)

        # Remove markdown code fences if present
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        try:
            plan = json.loads(response)

            if not isinstance(plan, list):
                raise ValueError("Plan is not a list.")

            for task in plan:
                if not isinstance(task, dict):
                    raise ValueError("Each task must be an object.")

                if "step" not in task or "task" not in task:
                    raise ValueError("Missing step/task keys.")

            return plan

        except Exception as e:
            print(f"Planner Retry {attempt + 1}: {e}")

    raise Exception("Planner failed to generate valid JSON.")