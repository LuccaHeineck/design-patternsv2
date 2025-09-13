from flask import Blueprint, jsonify, request
from patterns.decorator import (
    BasicNotification, EmailDecorator, SMSDecorator,
    PushDecorator, WhatsAppDecorator
)

notification_bp = Blueprint('notification', __name__)

@notification_bp.route('/api/notification', methods=['POST'])
def send_notification():
    data = request.json or {}
    message = data.get('message', 'Mensagem de teste')
    channels = data.get('channels', [])

    notification = BasicNotification()

    for channel in channels:
        if channel == 'email':
            notification = EmailDecorator(notification)
        elif channel == 'sms':
            notification = SMSDecorator(notification)
        elif channel == 'push':
            notification = PushDecorator(notification)
        elif channel == 'whatsapp':
            notification = WhatsAppDecorator(notification)
        
        print(notification)

    result = notification.send(message)
    return jsonify(result)
