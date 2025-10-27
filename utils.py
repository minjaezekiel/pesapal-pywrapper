import json
import aiohttp

async def log_request(method: str, url: str, payload: dict):
    print(f"[{method}] {url} | payload: {json.dumps(payload, indent=2)}")

async def send_request(method: str, url: str, payload: dict, headers: dict = None):
    await log_request(method, url, payload)
    try:
        async with aiohttp.ClientSession() as session:
            async with session.request(method, url, json=payload, headers=headers) as response:
                text = await response.text()
                print(f"✅ Response status: {response.status}")
                try:
                    return json.loads(text)
                except json.JSONDecodeError:
                    return {"error": "Invalid JSON response", "raw": text}
    except aiohttp.ClientError as e:
        print(f"❌ Request failed: {e}")
        return {"error": str(e)}
