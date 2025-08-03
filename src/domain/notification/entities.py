from uuid import UUID
from typing import Literal

from src.infrastructure.entities.base_entities import BaseEntity

NotificationSMSType = 'sms'
NotificationEmailType = 'email'
NotificationType = Literal[
    NotificationSMSType,
    NotificationEmailType
]

NotificationClassBookingConfirmation = 'booking_confirmation'
NotificationClassPaymentAcepted = 'payment_acepted'
NotificationClass = Literal[
    NotificationClassBookingConfirmation,
    NotificationClassPaymentAcepted,
]


class Notification(BaseEntity):
    user_id: UUID
    message: str
    notification_type: Literal['sms', 'email']
    notification_class: Literal['booking_confirmation', 'payment_acepted']
    status: str
