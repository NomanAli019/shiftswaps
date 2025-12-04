import asyncio
import aiohttp
import threading
import time
from Callbacks.keys import clientid, secret
from Database.DBoperations.UserOp import UserOperations
from Database.DBoperations.SubrciOp import SubscriptionOp
import requests
user_operations = UserOperations()
subsoperations = SubscriptionOp()

# Create a global Event object for cancellation
cancellation_event = threading.Event()

def get_paypal_access_token():
    """Get PayPal Access Token"""
    url = "https://api-m.sandbox.paypal.com/v1/oauth2/token"
    headers = {"Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded"}
    data = {"grant_type": "client_credentials"}
    response = requests.post(url, headers=headers, data=data, auth=(clientid, secret))
    return response.json()["access_token"]

async def runforsubs(subscriptionid, data , Nshifts):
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

        url = f"https://api-m.sandbox.paypal.com/v2/checkout/orders/{subscriptionid}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                if response.status == 200:
                    response_data = await response.json()
                    
                    if response_data.get("status") == "APPROVED":
                        print(response_data)
                        print(f"Payment approved for Order ID: {subscriptionid}")

                        # ✅ Capture the payment
                        capture_url = f"https://api-m.sandbox.paypal.com/v2/checkout/orders/{subscriptionid}/capture"
                        async with session.post(capture_url, headers=headers) as capture_response:
                            if capture_response.status == 201:
                                capture_data = await capture_response.json()
                                print(f"Payment captured: {capture_data}")
                                subsoperations.update_Sub(data , Nshifts)
                                return "COMPLETED"
                            else:
                                print(f"Capture failed: {capture_response.status}")
                                return "CAPTURE_FAILED"
                            
                    else:
                        print(f"Payment status: {response_data.get('status')} - Retrying in 10 sec...")

        # async with aiohttp.ClientSession() as session:
        #     async with session.get(url, headers=headers) as response:
        #         if response.status == 200:
        #             response_data = await response.json()
                    
        #             if response_data.get("status") == "APPROVED":
        #                 subsoperations.update_Sub(data , Nshifts)
                
        #         else:
        #             print(f"Payment status: {response_data.get('status')} - Retrying in 10 sec...")

        await asyncio.sleep(10)  # Wait for 10 seconds between checks

    raise Exception("Subscription status not found within timeout.")  # Handle timeout


def renew_run_usersub_check(subscriptionid, data , Nshifts):
    """Run payment check in a new thread"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(runforsubs(subscriptionid, data, Nshifts))
    # asyncio.run(runforsubs(subscriptionid, data, Nshifts))
    # loop = asyncio.new_event_loop()
    # asyncio.set_event_loop(loop)
    # try:
    #     status = loop.run_until_complete(runforsubs(subscriptionid, data  , Nshifts ))
        
    # except Exception as e:
    #     print(f"Error: {e}")
