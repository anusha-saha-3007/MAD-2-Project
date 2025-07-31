import os
import smtplib
from datetime import date, datetime
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from celery.schedules import crontab
from flask_smorest import Blueprint
from jinja2 import Template
from weasyprint import HTML

from config import ENVS
from extensions import api, celery
from models import Quiz, User


def register_manual_jobs():
    report_blp = Blueprint("report", __name__, url_prefix="/report")

    @report_blp.route("/monthly", methods=["GET"])
    def monthly_report_route():
        job = monthly_report.delay()
        return {"jobId": job.id}

    @report_blp.route("/daily-reminder", methods=["GET"])
    def daily_reminder_route():
        job = daily_reminder.delay()
        return {"jobId": job.id}

    api.register_blueprint(report_blp)


@celery.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(
        crontab(hour=19, minute=0, day_of_week="*"), daily_reminder.s()
    )

    sender.add_periodic_task(
        crontab(minute=0, hour=0, day_of_month=1),
        monthly_report.s(),
        name="monthly_report_task",
    )


def generate_and_send_report(
    user, subject, html_template_path, filename_builder, context
):
    with open(html_template_path) as file:
        template = Template(file.read())
    htmlstring = template.render(context)

    html = HTML(string=htmlstring)
    dir_path = f"static/pdf/{user.id}"
    os.makedirs(dir_path, exist_ok=True)

    filename = f"{dir_path}/{filename_builder()}.pdf"
    html.write_pdf(filename)

    msg = MIMEMultipart()
    msg["From"] = ENVS["SMTP_SERVER_EMAIL"]
    msg["To"] = user.email
    msg["Subject"] = subject
    msg.attach(MIMEText(htmlstring, "html"))

    with open(filename, "rb") as f:
        attachment = MIMEBase("application", "octet-stream")
        attachment.set_payload(f.read())

    encoders.encode_base64(attachment)
    attachment.add_header(
        "Content-Disposition",
        "attachment",
        filename=os.path.basename(filename),
    )
    msg.attach(attachment)

    server = smtplib.SMTP(
        host=ENVS["SMTP_SERVER_HOST"], port=ENVS["SMTP_SERVER_PORT"]
    )
    server.login(ENVS["SMTP_SERVER_EMAIL"], ENVS["SMTP_SERVER_PASSWORD"])
    server.send_message(msg)
    server.quit()


@celery.task()
def daily_reminder():
    today = date.today().strftime("%Y-%m-%d")
    quizzes = [
        q for q in Quiz.query.all() if q.date.strftime("%Y-%m-%d") == today
    ]
    if not quizzes:
        return

    for user in User.query.all():
        if not user.active:
            continue
        if user.role != "USER":
            continue
        generate_and_send_report(
            user=user,
            subject="Daily Quiz Reminder",
            html_template_path="templates/daily.html",
            filename_builder=lambda: (
                f"daily-{datetime.now().strftime('%Y-%m-%d')}"
            ),
            context={"user": user, "quizzes": quizzes},
        )


@celery.task()
def monthly_report():
    now = datetime.now()
    for user in User.query.all():
        attempts = [a for a in user.attempts if a.timestamp.month == now.month]
        if not attempts:
            continue
        if not user.active:
            continue
        if user.role != "USER":
            continue
        generate_and_send_report(
            user=user,
            subject="Monthly Report",
            html_template_path="templates/monthly.html",
            filename_builder=lambda: (
                f"monthly_report_{now.strftime('%Y-%m-%d')}"
            ),
            context={"user": user, "attempts": attempts},
        )
