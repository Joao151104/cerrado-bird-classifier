import smtplib
from email.message import EmailMessage

def notify_email(subject, body, to_email):
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = 'joaofilipedeoliveirasouza@gmail.com'
    msg['To'] = to_email
    senha = 'hyzw olji xmta vnrt'  # senha de app do Gmail

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('joaofilipedeoliveirasouza@gmail.com', senha)
        smtp.send_message(msg)

# Exemplo
notify_email(
    "Treinamento finalizado!",
    "Seu modelo terminou de treinar.",
    "jfos151104@outlook.com",
)
