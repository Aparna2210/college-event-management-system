from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4
from .models import Event, Registration
from reportlab.lib.utils import ImageReader
import os
from django.conf import settings

def registrations_list(request):
    registrations = Registration.objects.all()
    return render(request, 'events/registrations.html', {'registrations': registrations})


def winners_list(request):
    winners = Registration.objects.filter(is_winner=True)
    return render(request, 'events/winners.html', {'winners': winners})

def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/events.html', {'events': events})


def register(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == "POST":
        

        Registration.objects.create(
    name=request.POST.get('name'),
    email=request.POST.get('email'),
    phone=request.POST.get('phone', ''),
    department=request.POST.get('department', ''),
    semester=request.POST.get('semester', ''),
    team_name=request.POST.get('team_name', ''),
    event=event
)
        messages.success(request, "Registered successfully!")

        return redirect('/events/')

    return render(request, 'events/register.html', {'event': event})

def generate_certificate(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="certificate.pdf"'

    p = canvas.Canvas(response, pagesize=landscape(A4))
    width, height = landscape(A4)

    # =========================
    # BORDERS
    # =========================
    p.setLineWidth(3)
    p.rect(20, 20, width-40, height-40)

    p.setLineWidth(1)
    p.rect(30, 30, width-60, height-60)

    # =========================
    # LOGO
    # =========================
    logo_path = os.path.join(settings.MEDIA_ROOT, "event_images/logo.png")

    if os.path.exists(logo_path):
        p.drawImage(
            logo_path,
            width/2 - 30,
            485,
            width=60,
            height=60,
            preserveAspectRatio=True,
            mask='auto'
        )

    # =========================
    # COLLEGE NAME
    # =========================
    p.setFont("Helvetica-Bold", 22)
    p.drawCentredString(
        width/2,
        470,
        "ST. XAVIER'S COLLEGE, RANCHI"
    )

    # =========================
    # TITLE
    # =========================
    p.setFont("Times-Bold", 30)
    p.drawCentredString(
        width/2,
        420,
        "CERTIFICATE OF ACHIEVEMENT"
    )

    # =========================
    # CERTIFY TEXT
    # =========================
    p.setFont("Helvetica", 16)
    p.drawCentredString(
        width/2,
        370,
        "This is to certify that"
    )

    # =========================
    # STUDENT NAME
    # =========================
    p.setFont("Helvetica-Bold", 24)
    p.drawCentredString(
        width/2,
        325,
        registration.name.upper()
    )

    p.setFont("Helvetica", 14)
    p.drawCentredString(
        width/2,
        300,
        f"{registration.department} | Semester {registration.semester}"
    )

    # =========================
    # POSITION
    # =========================
    position = str(registration.position)

    if position == "1":
        position_text = "🥇 First"
    elif position == "2":
        position_text = "🥈 Second"
    elif position == "3":
        position_text = "🥉 Third"
    else:
        position_text = position

    p.setFont("Helvetica", 16)

    p.drawCentredString(
        width/2,
        280,
        f"has secured the {position_text} Position in"
    )

    # =========================
    # EVENT NAME
    # =========================
    p.setFont("Helvetica-Bold", 22)
    p.drawCentredString(
        width/2,
        240,
        registration.event.name.upper()
    )

    # =========================
    # DESCRIPTION
    # =========================
    p.setFont("Helvetica", 14)
    p.drawCentredString(
        width/2,
        190,
        "This award recognizes outstanding performance, dedication and excellence."
    )

    # =========================
    # CERTIFICATE ID
    # =========================
    certificate_id = f"SXC-{registration.id:04d}"

    p.setFont("Helvetica", 12)
    p.drawString(
        width-260,
        110,
        f"Certificate ID: {certificate_id}"
    )

    # =========================
    # DATE
    # =========================
    today = datetime.now().strftime("%d-%m-%Y")

    p.drawString(
            80,
            110,
            f"Date: {today}"
        )

    # =========================
    # SIGNATURES
    # =========================
    p.line(80, 70, 220, 70)
    p.drawString(95, 50, "Event Coordinator")

    p.line(width/2 - 70, 70, width/2 + 70, 70)
    p.drawString(width/2 - 40, 50, "Dean of Students")

    p.line(width-220, 70, width-80, 70)
    p.drawString(width-160, 50, "Principal")

    p.showPage()
    p.save()

    return response

def winners_list(request):

    winners = Registration.objects.filter(
        is_winner=True
    ).order_by('position')

    return render(
        request,
        'events/winners.html',
        {'winners': winners}
    )

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'events/event_detail.html', {'event': event})