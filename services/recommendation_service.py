from services.catalog_service import CatalogService
from services.gemini_service import generate_reply

catalog = CatalogService()


def _looks_like_comparison(message: str):
    msg = message.lower()
    return "compare" in msg or "difference" in msg


def _extract_compare_names(message: str):
    msg = message.lower()

    if " and " in msg:
        parts = msg.split(" and ")
    elif " vs " in msg:
        parts = msg.split(" vs ")
    elif " versus " in msg:
        parts = msg.split(" versus ")
    else:
        return None, None

    left = (
        parts[0]
        .replace("compare", "")
        .replace("difference between", "")
        .strip()
    )

    right = parts[1].strip()

    return left, right


def recommend(messages):

    user_message = messages[-1]["content"]

    # ----------------------------
    # Comparison Request
    # ----------------------------

    if _looks_like_comparison(user_message):

        first, second = _extract_compare_names(user_message)

        if first and second:

            a, b = catalog.compare(first, second)

            if a and b:

                comparison_prompt = f"""
Compare these two SHL assessments.

Assessment 1

{a}

Assessment 2

{b}

Explain:

1. Purpose
2. Skills measured
3. Which situations each is best suited for.

Keep answer concise.
"""

                reply = generate_reply(
                    comparison_prompt,
                    [a, b]
                )

                return {
                    "reply": reply,
                    "recommendations": [],
                    "end_of_conversation": False
                }

    # ----------------------------
    # Search Catalog
    # ----------------------------

    results = catalog.search(user_message)

    # ----------------------------
    # Clarification
    # ----------------------------

    if len(results) == 0:

        return {
            "reply": "Could you tell me the role, experience level, or skills you are hiring for?",
            "recommendations": [],
            "end_of_conversation": False
        }

    # ----------------------------
    # Gemini Explanation
    # ----------------------------

    reply = generate_reply(
        user_message,
        results
    )

    recommendations = []

    for item in results:

        recommendations.append({

            "name": item["name"],

            "url": item["link"],

            "test_type": ", ".join(
                item.get("keys", [])
            )
        })

    return {

        "reply": reply,

        "recommendations": recommendations,

        "end_of_conversation": False
    }