import asyncio
import os

from dotenv import load_dotenv
from rich import print
from rich.traceback import install
from web3 import AsyncWeb3, Web3, WebSocketProvider

from configs.veasf import filters
from utils.discord_bot import send_message_to_channel
from utils.veasf_locked_handler import LockResult, handle_lock_event

install()

load_dotenv()

MAINNET_WS_RPC_URL = os.getenv("MAINNET_WS_RPC_URL")


async def main():
    async_w3 = AsyncWeb3(WebSocketProvider(MAINNET_WS_RPC_URL))

    async for w3 in async_w3:
        print(f"w3 is connected: {await w3.is_connected()}")
        print("[green]Monitoring onchain events...")
        subs_tasks = []
        # Subscribe to log filters as defined in configs files
        for f in filters:
            task = asyncio.create_task(w3.eth.subscribe("logs", f))
            subs_tasks.append(task)

        await asyncio.gather(*subs_tasks)

        async for event in w3.socket.process_subscriptions():
            lock_result: LockResult | None = await handle_lock_event(event)
            if not lock_result:
                continue

            try:
                await send_message_to_channel(
                    amount=lock_result.amount,
                    weeks=lock_result.weeks,
                    txn_hash=lock_result.txn_hash,
                )
            except Exception as e:
                print(f"[DEBUG] ❌ Discord error: {e}")


if __name__ == "__main__":
    while True:
        try:
            asyncio.run(main())
        except Exception as e:
            print(e)
            continue
