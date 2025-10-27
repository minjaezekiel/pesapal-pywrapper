import asyncio
from pesapal_wrapper.config import PesapalConfig
from pesapal_wrapper.client import PesapalClient

async def main():
    config = PesapalConfig(
        consumer_key="your_consumer_key_here",
        consumer_secret="your_consumer_secret_here",
        env="sandbox"
    )

    pesapal = PesapalClient(config)

    order_details = {
        "currency": "KES",
        "amount": 1200.5,
        "description": "Purchase of 2 shirts",
        "callback_url": "https://yourapp.com/payment-complete",
        "cancellation_url": "https://yourapp.com/cancel",
        "branch": "Main Branch",
        "billing_address": {
            "email_address": "customer@example.com",
            "phone_number": "0712345678",
            "first_name": "Ezekiel",
            "last_name": "Minja",
            "line_1": "Mikocheni",
            "city": "Dar es Salaam",
            "country_code": "TZ"
        }
    }

    response = await pesapal.register_ipn_and_submit_order("https://yourapp.com/ipn", order_details)
    print(response)

if __name__ == "__main__":
    asyncio.run(main())
