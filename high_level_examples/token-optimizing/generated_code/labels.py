"""Generated from api-spec.json. Do not edit by hand."""

import requests

BASE_URL = "https://mail.example.com"


def list_labels(token):
    """GET /v1/labels"""
    return requests.get(
        BASE_URL + "/v1/labels",
        headers={"Authorization": "Bearer " + token},
        timeout=30,
    )
