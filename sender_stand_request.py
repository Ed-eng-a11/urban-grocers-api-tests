import requests

import configuration
import data


def post_new_user(body):
    """Create a user: POST /api/v1/users/"""
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers)


def post_new_client_kit(kit_body, auth_token):
    """Create a kit for the user that owns auth_token: POST /api/v1/kits"""
    auth_headers = data.headers.copy()
    auth_headers["Authorization"] = "Bearer " + auth_token
    return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                         json=kit_body,
                         headers=auth_headers)
