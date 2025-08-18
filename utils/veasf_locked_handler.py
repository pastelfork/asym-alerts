from dataclasses import dataclass

from eth_abi import decode
from rich import print
from rich.traceback import install
from web3 import Web3

install()


@dataclass
class LockResult:
    amount: int
    weeks: int
    txn_hash: str



async def handle_lock_event(event: dict):
    try:
        (amount, weeks) = decode(
            ["uint256", "uint256"],
            event["result"]["data"],
        )

        return LockResult(
            amount=amount,
            weeks=weeks,
            txn_hash=Web3.to_hex(event["result"]["transactionHash"]),
        )

    except Exception as e:
        print(f"Error in handle_lock_event: {e}")
        return None
