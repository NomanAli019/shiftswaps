import asyncio
import aiohttp
import threading
import time
from datetime import datetime
from Callbacks.keys import clientid, secret
import requests

from Database.DBoperations.UserOp import UserOperations
from Database.DBoperations.SubrciOp import SubscriptionOp
from Database.DBoperations.RecivedShiftOp import RecivedSheds

user_operations = UserOperations()
subsoperations = SubscriptionOp()
reciveshed = RecivedSheds()

async def checkingsubcription():
    while True:
        try:
            subsdata = subsoperations.get_allsubs()
            if subsdata:
                for sub in subsdata:
                    sub_id = sub.Subscriptionsid
                    url = f"https://api-m.sandbox.paypal.com/v1/billing/subscriptions/{sub_id}"
                    async with aiohttp.ClientSession() as session:
                        async with session.get(url, auth=aiohttp.BasicAuth(clientid, secret)) as response:
                            if response.status == 200:
                                subscription_status = await response.json()
                                if subscription_status["status"] == "ACTIVE":
                                    end_time = datetime.fromisoformat(sub.end_time)
                                    current_time = datetime.now()
                                    if end_time < current_time:
                                        subsoperations.update_Sub(sub_id)
                                else:
                                    subuser_data = subsoperations.get_usersubdata(sub.subscriptionid)
                                    user_id = subuser_data.user_id
                                    user_operations.delete_user(int(user_id))
                                    subsoperations.delete_sub(user_id)
                                    
                                    url = f"https://api-m.sandbox.paypal.com/v1/billing/subscriptions/{sub_id}/cancel"
                                    headers = {
                                        "Content-Type": "application/json"
                                    }
                                    cancel_note = {
                                        "reason": "Customer requested cancellation."
                                    }
                                    response = requests.post(url, headers=headers, json=cancel_note, auth=(clientid, secret))
                                    
                                    if response.status_code == 204:
                                        print("Subscription canceled successfully.")
                                    else:
                                        print("Error canceling subscription:", response.text)
                                        
                                    
        except Exception as e:
            print(f"An error occurred: {e}")
            await asyncio.sleep(10)

# To run the async function in a thread
def start_checking_subscription():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(checkingsubcription())
        
    except Exception as e:
        print(f"Error: {e}")


