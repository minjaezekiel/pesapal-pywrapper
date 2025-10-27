import uuid
from .config import PesapalConfig
from . import endpoints
from .utils import send_request

class PesapalClient:
    """Asynchronous Pesapal API Client"""

    def __init__(self, config: PesapalConfig):
        self.config = config
        self.token_data = None

    async def get_token(self):
        """Request a new access token"""
        url = self.config.base_url + endpoints.AUTH_TOKEN
        payload = {
            "consumer_key": self.config.consumer_key,
            "consumer_secret": self.config.consumer_secret
        }
        response = await send_request("POST", url, payload)
        if "token" in response:
            self.token_data = response
            print("🔑 Token retrieved successfully")
        else:
            print("⚠️ Failed to retrieve token")
        return response

    async def _headers(self):
        if not self.token_data:
            await self.get_token()
        return {"Authorization": f"Bearer {self.token_data['token']}"}

    async def register_ipn(self, ipn_url: str, name: str = "MainIPN", method: str = "POST"):
        """Register IPN URL and return its ID"""
        url = self.config.base_url + endpoints.REGISTER_IPN
        payload = {
            "url": ipn_url,
            "ipn_notification_type": method,
            "ipn_notification_name": name
        }
        headers = await self._headers()
        response = await send_request("POST", url, payload, headers)
        if response.get("ipn_id"):
            print(f"✅ IPN registered: {response['ipn_id']}")
        else:
            print("⚠️ IPN registration failed")
        return response

    async def submit_order(self, ipn_id: str, order_details: dict):
        """Submit a Pesapal order"""
        url = self.config.base_url + endpoints.SUBMIT_ORDER
        order_id = f"ORDER-{uuid.uuid4().hex[:12]}"
        payload = {
            "id": order_id,
            "notification_id": ipn_id,
            **order_details
        }
        headers = await self._headers()
        return await send_request("POST", url, payload, headers)

    async def register_ipn_and_submit_order(self, ipn_url: str, order_details: dict):
        """Chained call: register IPN then submit order"""
        ipn_response = await self.register_ipn(ipn_url)
        ipn_id = ipn_response.get("ipn_id")
        if not ipn_id:
            raise Exception("IPN registration failed. Cannot proceed to order submission.")
        return await self.submit_order(ipn_id, order_details)
