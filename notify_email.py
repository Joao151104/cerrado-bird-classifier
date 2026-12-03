"""Envia um e-mail avisando que o treinamento terminou.

As credenciais vêm de variáveis de ambiente, nunca do código:

    export NOTIFY_EMAIL_FROM="seu-email@gmail.com"
    export NOTIFY_EMAIL_PASSWORD="senha-de-app-do-gmail"
    export NOTIFY_EMAIL_TO="destino@exemplo.com"
"""
import os
import smtplib
from email.message import EmailMessage


def notify_email(subject, body, to_email=None):
    sender = os.environ["NOTIFY_EMAIL_FROM"]
    password = os.environ["NOTIFY_EMAIL_PASSWORD"]
    to_email = to_email or os.environ["NOTIFY_EMAIL_TO"]

    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = to_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)


if __name__ == "__main__":
    notify_email("Treinamento finalizado", "O modelo terminou de treinar.")
