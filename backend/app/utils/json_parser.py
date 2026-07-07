import json
import re


def extract_json(text: str):
    """
    Extracts valid JSON from messy LLM output
    """

    try:
        # Case 1: already valid JSON
        return json.loads(text)

    except Exception:
        pass

    # Case 2: extract JSON inside text
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except Exception:
            return None

    return None