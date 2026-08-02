import unittest
from email import message_from_string
from unittest.mock import patch

from notify_emailer.config import Config
from notify_emailer.sender import EmailNotifier


class EmailNotifierSmokeTest(unittest.TestCase):
    def test_send_error_email_renders_and_sends_html_message(self):
        config = Config(
            server="smtp.example.com",
            port=2525,
            from_addr="alerts@example.com",
            to_addr="ops@example.com",
            application="billing-api",
            subject="Billing API error",
        )

        with patch("notify_emailer.sender.smtplib.SMTP") as smtp:
            notifier = EmailNotifier(config)
            notifier.send_error_email("Database unavailable", "Connection timed out")

        smtp.assert_called_once_with("smtp.example.com", port=2525)
        smtp.return_value.__enter__.return_value.sendmail.assert_called_once()

        from_addr, to_addr, raw_message = (
            smtp.return_value.__enter__.return_value.sendmail.call_args.args
        )
        self.assertEqual(from_addr, "alerts@example.com")
        self.assertEqual(to_addr, "ops@example.com")

        message = message_from_string(raw_message)
        self.assertEqual(message["Subject"], "Billing API error")
        self.assertEqual(message["From"], "alerts@example.com")
        self.assertEqual(message["To"], "ops@example.com")

        html = message.get_payload(0).get_payload(decode=True).decode()
        self.assertIn("An Error Occurred in billing-api", html)
        self.assertIn("Database unavailable", html)
        self.assertIn("Connection timed out", html)


if __name__ == "__main__":
    unittest.main()
