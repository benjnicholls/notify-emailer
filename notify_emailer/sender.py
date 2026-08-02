import os
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from string import Template

from .config import Config


class EmailNotifier:
    def __init__(self, config_object: Config):
        self.config: Config = config_object

        template_path = os.path.join(os.path.dirname(__file__), "email_template.html")
        with open(template_path, "r") as f:
            self.template: Template = Template(f.read())

    def send_error_email(self, error_message: str, error_details: str):
        msg = MIMEMultipart("alternative")
        msg["Subject"] = self.config.subject
        msg["From"] = self.config.from_addr
        msg["To"] = self.config.to_addr
        ts = datetime.now().isoformat(sep=" ", timespec="seconds")

        html_content = self.template.substitute(
            timestamp=ts,
            application=self.config.application,
            error_message=error_message,
            error_details=error_details
        )
        msg.attach(MIMEText(html_content, "html"))

        with smtplib.SMTP(self.config.server, port=self.config.port) as server:
            _ = server.sendmail(self.config.from_addr, self.config.to_addr, msg.as_string())

