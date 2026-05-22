from services.language import detect_language
from scheduler.appointments import book_appointment

def process_user_input(text, session_id):

    lang = detect_language(text)

    # VERY SIMPLE INTENT DETECTION (upgrade later with LLM)
    if "book" in text.lower() or "appointment" in text.lower():

        result = book_appointment(
            patient_id=session_id,
            doctor="cardiologist",
            time="tomorrow 10AM"
        )

        return {
            "language": lang,
            "response": result
        }

    return {
        "language": lang,
        "response": "Sorry, I didn't understand"
    } 
