from dataclasses import dataclass

import httpx
from eth_abi import decode
from rich import print
from rich.traceback import install
from web3 import Web3

install()


PRECISION = 10**18


@dataclass
class DepositResult:
    cvx_amount: float
    cvx_price: float
    afcvx_amount: float
    txn_hash: str


def fetch_cvx_price(search_width: str = "4h") -> float | None:
    # Fetch CVX price from Defillama API
    try:
        res = httpx.get(
            f"https://coins.llama.fi/prices/current/coingecko:convex-finance?searchWidth={search_width}"
        )
        price: float = res.json()["coins"]["coingecko:convex-finance"]["price"]
        return price
    except Exception as e:
        print(f"Error in fetch_cvx_price: {e}")
        return None


async def handle_deposit_event(event: dict):
    try:
        (assets, shares) = decode(
            ["uint256", "uint256"],
            event["result"]["data"],
        )

        price = fetch_cvx_price()

        return DepositResult(
            cvx_amount=assets / PRECISION,
            cvx_price=price,
            afcvx_amount=shares / PRECISION,
            txn_hash=Web3.to_hex(event["result"]["transactionHash"]),
        )

    except Exception as e:
        print(f"Error in handle_deposit_event: {e}")
        return None
