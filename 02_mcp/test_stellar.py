import json
import requests

from stellar_tools import (
    horizon_get,
    get_stellar_account,
    get_stellar_balances,
    get_stellar_transactions
)


def main():

    print("--- Testing Stellar Horizon API ---")

    try:

        # Discover an existing public account
        data = horizon_get(
            "transactions",
            params={
                "limit": 1,
                "order": "desc"
            }
        )

        account_id = data["_embedded"]["records"][0]["source_account"]

        print("\nPublic account:", account_id)

        print("\n--- Account Information ---")

        print(json.dumps(
            get_stellar_account(account_id),
            indent=2
        ))

        print("\n--- Asset Balances ---")

        print(json.dumps(
            get_stellar_balances(account_id),
            indent=2
        ))

        print("\n--- Recent Transactions ---")

        print(json.dumps(
            get_stellar_transactions(account_id, limit=3),
            indent=2
        ))

    except requests.RequestException as error:

        print(f"\nHorizon API error: {error}")

        if error.response is not None:
            print("\nAPI response:")
            print(error.response.text)

    except (KeyError, IndexError, ValueError) as error:

        print(f"\nData error: {error}")


if __name__ == "__main__":
    main()