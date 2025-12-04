import asyncio
import aiohttp
import threading
import time
from Callbacks.keys import clientid, secret
import requests
from Database.DBoperations.RecivedShiftOp import RecivedSheds
from Database.DBoperations.SentShiftOp import SentShedRequest
from Database.DBoperations.indusersubop import InusersOperatinos
# Create a global Event object for cancellation
cancellation_event = threading.Event()
indusersubop = InusersOperatinos()
shitsrequests = RecivedSheds()
sentShedreq = SentShedRequest()

def get_paypal_access_token():
    """Get PayPal Access Token"""
    url = "https://api-m.sandbox.paypal.com/v1/oauth2/token"
    headers = {"Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded"}
    data = {"grant_type": "client_credentials"}
    response = requests.post(url, headers=headers, data=data, auth=(clientid, secret))
    return response.json()["access_token"]

async def indrunforOrders(order_id , jobposter_userid):
    start_time = time.time()
    access_token = get_paypal_access_token()
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    start_time = time.time()
    while time.time() - start_time < 600:
        if cancellation_event.is_set():
            print("Cancellation requested. Exiting loop.")
            return "CANCELLED"

        url = f"https://api-m.sandbox.paypal.com/v2/checkout/orders/{order_id}"  
        # url = f'https://api-m.sandbox.paypal.com/v2/checkout/orders/{order_id}/capture'
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
        # response = requests.post(url, headers=headers, auth=(clientid, secret))
                if response.status == 200:
                    response_data = await response.json()
                    if response_data.get("status") == "APPROVED":
                        indusersubop.insert_Sub(jobposter_userid , 'limited' , 1)
                        return 1
                    else:
                        print(f"Payment status: {response_data.get('status')} - Retrying in 10 sec...")

        
            

        
          # Wait for 10 seconds between checks

    return 0


def indrun_userorder_check(order_id ,  jobposter_userid):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        status = loop.run_until_complete(indrunforOrders(order_id , jobposter_userid))
    except Exception as e:
        print(f"Error: {e}")
