from dataclasses import dataclass

DEFAULT_SUBJECT = "App Error Notification"


@dataclass
class Config:
    server: str
    port: int
    from_addr: str
    to_addr: str
    application: str
    subject: str = DEFAULT_SUBJECT

