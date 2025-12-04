import asyncio
import aiohttp
import threading
import time
from Callbacks.keys import clientid, secret
import requests
from Database.DBoperations.RecivedShiftOp import RecivedSheds
from Database.DBoperations.SentShiftOp import SentShedRequest
# Create a global Event object for cancellation
cancellation_event = threading.Event()
shitsrequests = RecivedSheds()
sentShedreq = SentShedRequest()
async def runforOrders(order_id , mail , msg , job_id ,user_id , reciver_id , jobposter_userid):
    start_time = time.time()
    while time.time() - start_time < 600:  # 10 minutes in seconds
        url = f'https://api-m.sandbox.paypal.com/v2/checkout/orders/{order_id}/capture'
        headers = {
            "Content-Type": "application/json"
        }
        response = requests.post(url, headers=headers, auth=(clientid, secret))
        if response.status_code == 201:
            capture_data = response.json()
            mail.send(msg)
            shitsrequests.insert_recived(job_id, user_id, reciver_id , jobposter_userid)
            sentShedreq.insert_sent(job_id , user_id ,jobposter_userid )
            return 1
        else:
            print("Error capturing payment:")
            await asyncio.sleep(10)
        
          # Wait for 10 seconds between checks

    return 0


def run_userorder_check(order_id , mail , msg , job_id ,user_id , reciver_id , jobposter_userid):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        status = loop.run_until_complete(runforOrders(order_id , mail , msg , job_id ,user_id , reciver_id , jobposter_userid))
    except Exception as e:
        print(f"Error: {e}")
