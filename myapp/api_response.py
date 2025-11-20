import openai
from config import Config

openai.api_key = Config.OPENAI_API_KEY 
MODEL_NAME = Config.MODEL_NAME


def get_ai_response(input_text):
    """Send input_text to GPT-5-Nano and return the assistant's response or an error string."""
    if input_text == "":
        return ""
    output_text = "No input provided"

    try:
        response = openai.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": input_text}]
        )

        # Extract assistant reply safely
        assistant_reply = ""
        if hasattr(response, "choices") and response.choices:
            choice = response.choices[0]
            if isinstance(choice, dict):
                output_text = choice.get("message", {}).get("content", "")
            else:
                output_text = getattr(choice.message, "content", "")

    except Exception as e:
        output_text = f"Error: {e}"

    return output_text

