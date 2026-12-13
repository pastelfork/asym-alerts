import os

import hikari
from dotenv import load_dotenv

load_dotenv()

DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")


async def send_message_to_channel(
    cvx_amount: float,
    cvx_price: float,
    afcvx_amount: float,
    txn_hash: str | None = None,
):
    rest = hikari.RESTApp()

    await rest.start()

    message = format_message(cvx_amount, cvx_price, afcvx_amount, txn_hash)

    # We acquire a client with a given token. This allows one REST app instance
    # with one internal connection pool to be reused.
    async with rest.acquire(DISCORD_BOT_TOKEN, "Bot") as client:
        await client.create_message(
            CHANNEL_ID,
            embed=hikari.Embed(
                description=message,
            ),
        )

    await rest.close()


def format_message(
    cvx_amount: float,
    cvx_price: float,
    afcvx_amount: float,
    txn_hash: str | None = None,
) -> str:
    cvx_amount_str = f"{round(cvx_amount, 2):,}"
    cvx_value_str = f"(${round(cvx_amount * cvx_price, 2):,})" if cvx_price else ""
    afcvx_amount_str = f"{round(afcvx_amount, 2):,}"
    txn_link_str = f"\n[TX](https://etherscan.io/tx/{txn_hash})" if txn_hash else ""
    emoji_str = "🟣" * min(max(int(afcvx_amount * 0.05), 1), 162)
    message = f"**afCVX Mint!** \n{emoji_str} \n**CVX Deposited:** {cvx_amount_str} CVX {cvx_value_str} \n**Minted:** {afcvx_amount_str} afCVX {txn_link_str}"
    return message
