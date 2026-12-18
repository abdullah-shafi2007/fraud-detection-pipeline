import requests


def send_transaction(
    transaction,
    api_url,
    session
):
    response = session.post(
        api_url,
        json=transaction,
        timeout=(3, 10)
    )

    response.raise_for_status()

    return response