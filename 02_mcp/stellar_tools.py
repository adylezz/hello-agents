import requests


HORIZON_URL = "https://horizon.stellar.org"
TIMEOUT = 15


def horizon_get(endpoint: str, params: dict | None = None) -> dict:
    """Send a GET request to the Stellar Horizon API."""

    response = requests.get(
        f"{HORIZON_URL}/{endpoint}",
        params=params,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    return response.json()


def get_stellar_account(account_id: str) -> dict:
    """Retrieve public information about a Stellar account."""

    account = horizon_get(f"accounts/{account_id}")

    return {
        "account_id": account["account_id"],
        "sequence": account["sequence"],
        "subentry_count": account["subentry_count"],
        "last_modified_ledger": account["last_modified_ledger"],
        "num_sponsoring": account.get("num_sponsoring", 0),
        "num_sponsored": account.get("num_sponsored", 0)
    }


def get_stellar_balances(account_id: str) -> list[dict]:
    """Retrieve the native and issued asset balances of a Stellar account."""

    account = horizon_get(f"accounts/{account_id}")

    balances = []

    for balance in account["balances"]:

        balances.append({
            "asset_type": balance["asset_type"],
            "asset_code": (
                "XLM"
                if balance["asset_type"] == "native"
                else balance.get("asset_code")
            ),
            "asset_issuer": balance.get("asset_issuer"),
            "liquidity_pool_id": balance.get("liquidity_pool_id"),
            "balance": balance["balance"]
        })

    return balances


def get_stellar_transactions(
    account_id: str,
    limit: int = 5
) -> list[dict]:
    """Retrieve recent transactions associated with a Stellar account."""

    if not 1 <= limit <= 20:
        raise ValueError("Limit must be between 1 and 20.")

    data = horizon_get(
        f"accounts/{account_id}/transactions",
        params={
            "limit": limit,
            "order": "desc"
        }
    )

    transactions = []

    for transaction in data["_embedded"]["records"]:

        transactions.append({
            "hash": transaction["hash"],
            "created_at": transaction["created_at"],
            "successful": transaction["successful"],
            "source_account": transaction["source_account"],
            "fee_charged_stroops": transaction["fee_charged"],
            "operation_count": transaction["operation_count"]
        })

    return transactions