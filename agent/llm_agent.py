import openai
from services.language import detect_language
from scheduler.appointments import handle_appointment

openai.api_key = "YOUR_OPENAI_KEY"


async def process_user_message(text: str):

    language = detect_language(text)

    prompt = f"""
    You are a clinical appointment assistant.

    User message: {text}

    Return JSON with intent:
    - book
    - cancel
    - reschedule
    - query
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    reply = response["choices"][0]["message"]["content"]

    # send to tool system
    result = handle_appointment(reply)

    return result 
