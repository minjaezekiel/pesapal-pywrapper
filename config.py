#Developed By Ezekiel Minja
#M Enterprise

class PesapalConfig:
    """Handles configuration for Pesapal API"""

    BASE_URLS = {
        "sandbox": "https://cybqa.pesapal.com/pesapalv3/api",
        "production": "https://pay.pesapal.com/v3/api"
    }

    def __init__(self, consumer_key: str, consumer_secret: str, env: str = "sandbox"):
        if env not in self.BASE_URLS:
            raise ValueError("Environment must be either 'sandbox' or 'production'")

        self.consumer_key = consumer_key
        self.consumer_secret = consumer_secret
        self.env = env
        self.base_url = self.BASE_URLS[env]
