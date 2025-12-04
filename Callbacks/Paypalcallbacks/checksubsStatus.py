import asyncio
import aiohttp
import threading
import time
import requests
import json
from Callbacks.keys import clientid, secret
from Database.DBoperations.UserOp import UserOperations
from Database.DBoperations.SubrciOp import SubscriptionOp

# Initialize database operations
user_operations = UserOperations()
subsoperations = SubscriptionOp()

# Global event to allow cancellation
cancellation_event = threading.Event()

def get_paypal_access_token():
    """Get PayPal Access Token"""
    url = "https://api-m.sandbox.paypal.com/v1/oauth2/token"
    headers = {"Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded"}
    data = {"grant_type": "client_credentials"}
    response = requests.post(url, headers=headers, data=data, auth=(clientid, secret))
    return response.json()["access_token"]

async def runforsubs(order_id, data, duration, Nshifts):
    """Check transaction status and process subscription"""
    start_time = time.time()
    access_token = get_paypal_access_token()
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    while time.time() - start_time < 600:  # 10-minute timeout
        if cancellation_event.is_set():
            print("Cancellation requested. Exiting loop.")
            return "CANCELLED"

        url = f"https://api-m.sandbox.paypal.com/v2/checkout/orders/{order_id}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                if response.status == 200:
                    response_data = await response.json()
                    
                    if response_data.get("status") == "APPROVED":
                        print(response_data)
                        print(f"Payment approved for Order ID: {order_id}")

                        # ✅ Capture the payment
                        capture_url = f"https://api-m.sandbox.paypal.com/v2/checkout/orders/{order_id}/capture"
                        async with session.post(capture_url, headers=headers) as capture_response:
                            if capture_response.status == 201:
                                capture_data = await capture_response.json()
                                print(f"Payment captured: {capture_data}")

                                # Insert user into database
                                user_insertion = user_operations.insert_user(
                                    data["first_name"], data["last_name"], data["email"], data["phone_number"],
                                    data["street_address"], data["city"], data["state"], data["zip_code"],
                                    data["company"], data["shift"], data["password"]
                                )

                                getuserinfo = user_operations.check_user(data["email"], data["password"])
                                subsoperations.insert_Sub(getuserinfo['id'], duration, Nshifts)
                                return "COMPLETED"
                            else:
                                print(f"Capture failed: {capture_response.status}")
                                return "CAPTURE_FAILED"

                    else:
                        print(f"Payment status: {response_data.get('status')} - Retrying in 10 sec...")

        await asyncio.sleep(10)

    raise Exception("Subscription status not found within timeout.")


def run_usersub_check(order_id, data, duration, Nshifts):
    """Run payment check in a new thread"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(runforsubs(order_id, data, duration, Nshifts))

