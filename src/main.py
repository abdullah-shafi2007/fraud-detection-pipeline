import json
import time

import requests
from src.transaction_generator import generate_transaction
from src.api_client import send_transaction
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    URL = os.getenv("API_URL")

    try:
        #create the session
        with requests.Session() as session:
            while True:
                #get the transaction
                transaction = generate_transaction()
                print(json.dumps(transaction))
                try: 
                    response = send_transaction(transaction, URL, session)
                    print(response.status_code)
                    print(response.json())

                except requests.exceptions.RequestException as e:
                    print(e)

                time.sleep(1)


    except KeyboardInterrupt:
        print("\nTransaction generator stopped.")


if __name__ == "__main__":
    main()