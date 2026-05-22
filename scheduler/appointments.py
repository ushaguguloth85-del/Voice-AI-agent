appointments = []


def handle_appointment(data):

    if "book" in data:
        return "✅ Appointment booked successfully"

    if "cancel" in data:
        return "❌ Appointment cancelled"

    if "reschedule" in data:
        return "🔄 Appointment rescheduled"

    return "⚠️ Unable to process request" 
 
