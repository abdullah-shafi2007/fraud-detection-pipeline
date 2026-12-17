import json
import time

from src.transaction_generator import generate_transaction


def main():
    try:
        while True:
            transaction = generate_transaction()

            print(json.dumps(transaction))

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nTransaction generator stopped.")


if __name__ == "__main__":
    main()