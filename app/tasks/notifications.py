from app.celery_worker import celery_app
from app.services.notifications import send_whatsapp_message, send_email

@celery_app.task
def send_homework_notifications(student_contacts: list, message: str):
    for contact in student_contacts:
        phone = contact["phone"]
        email = contact["email"]
        send_whatsapp_message(phone, message)
        send_email(email, "Homework Notification", message)


from app.celery_worker import celery_app
from app.services.notifications import send_whatsapp_message, send_email

@celery_app.task
def send_fee_reminders_async(reminders: list, month: str):
    for r in reminders:
        message = (
            f"💰 Fee Reminder\n"
            f"Dear Parent, your child's fee of Rs. {r['amount']} for {month} is unpaid.\n"
            f"Please submit it at your earliest.\n- School"
        )
        send_whatsapp_message(r['phone'], message)
        send_email(r['email'], "Fee Reminder", message)


@celery_app.task
def notify_leave_approval(email: str, phone: str, date: str, reason: str, status: str):
    msg = (
        f"{'✅' if status == 'approved' else '❌'} Leave {status.capitalize()} for {date}.\n"
        f"Reason: {reason}"
    )
    send_whatsapp_message(phone, msg)
    send_email(email, f"Leave {status.capitalize()}", msg)

@celery_app.task
def notify_absent_parents(absentees: list, date: str):
    for a in absentees:
        msg = f"🚨 Absence Alert\nYour child was absent on {date}.\n- School"
        send_whatsapp_message(a["phone"], msg)
        send_email(a["email"], "Absence Notification", msg)

