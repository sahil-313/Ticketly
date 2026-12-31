import io

from django.shortcuts import get_object_or_404
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfgen import canvas

from .models import Ticket, Event

def generate_ticket(request, event_id, amount, payment_method):
    user = request.user
    event = get_object_or_404(Event, id=event_id)

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    styles = getSampleStyleSheet()
    title_style = styles['Title']
    normal_style = styles['BodyText']

    p.setStrokeColor(colors.blue)
    p.setLineWidth(5)
    p.rect(30, 30, width - 60, height - 60)

    p.setFillColor(colors.green)
    p.setLineWidth(5)
    p.rect(30, 30, width - 60, height - 60)

    p.setFillColor(colors.lightblue)
    p.circle(width / 2, height / 2, 50, stroke=1, fill=1)

    p.setFont("Helvetica-Bold", 24)
    p.setFillColor(colors.red)
    p.drawCentredString(width / 2, height - 100, f"Event: {event.title}")

    p.setFont("Helvetica", 14)
    p.setFillColor(colors.black)
    p.drawString(100, height - 150, f"Date: {event.date.strftime('%b %d %Y, %I:%M %p')}")
    p.drawString(100, height - 170, f"Type: {event.event_type}")
    if event.event_type == 'physical':
        p.drawString(100, height - 190, f"Location: {event.location}")
    else:
        p.drawString(100, height - 190, f"Online Platform: {event.online_platform}")
        p.drawString(100, height - 210, f"Online URL: {event.online_url}")
    p.drawString(100, height - 230, f"Ticket Price: {event.ticket_price}")

    p.drawString(100, height - 270, f"Purchased By: {user.username}")
    p.drawString(100, height - 290, f"Amount Paid: ${amount}")
    p.drawString(100, height - 310, f"Payment Method: {payment_method}")

    p.setFont("Helvetica-Oblique", 10)
    p.setFillColor(colors.gray)
    p.drawCentredString(width / 2, 40, "Thank you for your purchase!")

    p.showPage()
    p.save()

    buffer.seek(0)
    ticket_file_name = f"ticket_{user.id}_{event.id}.pdf"
    ticket = Ticket.objects.create(user=user, event=event)
    ticket.ticket_file.save(ticket_file_name, buffer)

    return {"id": ticket.id, "message": "Ticket purchased and generated successfully"}
