from pydantic import BaseModel
from datetime import datetime
import uuid


class SlimEnvelope(BaseModel):

    slim_version: str = "1.0"

    message_id: str
    sender_agent: str
    receiver_agent: str

    message_type: str

    capability: str

    timestamp: str

    payload: dict


def create_slim_message(sender, receiver, capability, payload):

    return SlimEnvelope(

        message_id=str(uuid.uuid4()),

        sender_agent=sender,

        receiver_agent=receiver,

        message_type="task_request",

        capability=capability,

        timestamp=str(datetime.utcnow()),

        payload=payload
    )   