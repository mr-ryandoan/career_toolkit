"""Generated from api-spec.json. Do not edit by hand."""

import requests

BASE_URL = "https://mail.example.com"


def list_messages(token):
    """GET /v1/messages"""
    return requests.get(
        BASE_URL + "/v1/messages",
        headers={"Authorization": "Bearer " + token},
        timeout=30,
    )


def send_message(token, to, subject, body):
    """POST /v1/messages"""
    return requests.post(
        BASE_URL + "/v1/messages",
        headers={"Authorization": "Bearer " + token},
        json={"to": to, "subject": subject, "body": body},
        timeout=30,
    )


def get_message(token, message_id):
    """GET /v1/messages/{message_id}"""
    return requests.get(
        BASE_URL + "/v1/messages/" + message_id,
        headers={"Authorization": "Bearer " + token},
        timeout=30,
    )


def delete_message(token, message_id):
    """DELETE /v1/messages/{message_id}"""
    return requests.delete(
        BASE_URL + "/v1/messages/" + message_id,
        headers={"Authorization": "Bearer " + token},
        timeout=30,
    )
