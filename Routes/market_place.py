from flask import Blueprint, request, redirect, url_for, session, render_template , flash 
from flask import jsonify
from Database.DBoperations.RecivedShiftOp import RecivedSheds
from Database.DBoperations.SentShiftOp import SentShedRequest
from Database.DBoperations.SubrciOp import SubscriptionOp
from datetime import datetime
import requests
import json
from Callbacks.keys import clientid , secret
from Callbacks.Paypalcallbacks.checkorderStatus import run_userorder_check
from Callbacks.Paypalcallbacks.indcheckorderstatus import indrun_userorder_check
import threading
from Database.DBoperations.indusersubop import InusersOperatinos
from Database.DBoperations.UserOp import UserOperations
from flask_mail import Message
from Database.DBoperations.SheduleOp import Sheduling
subinduserop = InusersOperatinos()
shedops = Sheduling()
subop = SubscriptionOp() 


userops = UserOperations()
shitsrequests = RecivedSheds()
sentShedreq = SentShedRequest()



def create_market_place_blueprint(mail):
    market_placeform = Blueprint('market_placeform', __name__)

    @market_placeform.route('/selectmarketplace', methods=['POST'])
    def selectmarketplace():
        data = request.json
        if not data:
            return jsonify({"error": "No data received"}), 400
        
        user_id = data.get("userId")
        job_id = data.get("jobId")

        if user_id and job_id:
            user_data = session.get('user_data')
            jobposter_userid  = user_data['id']
            subdata = subop.checksub_detail(jobposter_userid)
            if subdata:
                if subdata.TnOfShifts > 0:
                    if int(user_id) != jobposter_userid:
                        reciver_id = user_id
                        check_request = shitsrequests.check_existing_request(job_id , reciver_id , jobposter_userid)
                        if check_request:
                            shiftdata = shedops.get_requested_recivedShed(job_id , user_id )
                            userdatafromdb = userops.get_user(int(user_id))
                            if userdatafromdb:
                                recipient_email = user_data['email']
                                recipient_name = user_data['first_name']

                                msg = Message(
                                'Sent Proposal Details',
                                sender='david@shift-ally.com',
                                recipients=[recipient_email])
                                msg.body = (
                                    f"Dear {recipient_name},\n\n"
                                    "Thank you for your interest in the proposed job shift. Below are the details of the shift for your consideration:\n\n"
                                    f"Job Title: {shiftdata['shed_description']}\n"
                                    f"Shift Date: {shiftdata['shed_startdate']} - {shiftdata['shed_enddate']}\n"
                                    f"Duration: {shiftdata['shed_duration_hours']} hours\n"
                                    f"Location: {shiftdata['shed_location']}\n"
                                    f"Hourly Rate: ${shiftdata['shed_hourly_rate']}/hour\n"
                                    f"Status: {shiftdata['shed_status']}\n\n"
                                    f"Job Poster Name: {userdatafromdb.first_name} {userdatafromdb.last_name} \n\n"
                                    f"Job Poster Email : {userdatafromdb.email} \n\n"
                                    f"Job Poster Phone : {userdatafromdb.phone_number} \n\n"
                                    f"Job Poster Address : {userdatafromdb.state} {userdatafromdb.street_address} \n\n"
                                    "If these details work for you, please reply to this email to confirm your acceptance. "
                                    "Should you have any questions or require further information, feel free to reach out.\n\n"
                                    "Looking forward to your response.\n\n"
                                    "Best regards,\n"
                                    "Yousaf Rafique || Hassan Bilal\n"
                                    "ShiftSwap Team"
                                )
                                mail.send(msg)
                                shitsrequests.insert_recived(job_id, user_id, reciver_id , jobposter_userid)
                                sentShedreq.insert_sent(job_id , user_id ,jobposter_userid )
                                subop.updated_sub_minus(jobposter_userid)

                                return jsonify({"success": f"Proposal sent successfully And Email Send to {recipient_email} successfully !."}), 200
                            else:
                                return jsonify({"error": "Job Posting User Not Found!"}), 400

                        else:
                            return jsonify({"error": "You have already Submitted proposal to this job!"}), 400
                    else:
                        # Return an error response if the user tries to send a proposal to their own shift
                        return jsonify({"error": "You cannot send a proposal to your own shift!"}), 400
                else:
                    offer = [
                        {"shifts": 100, "price": 100},
                        {"shifts": 200, "price": 160},
                        {"shifts": 300, "price": 300},
                        {"shifts": "unlimited", "price": 500}
                    ]
                    return jsonify({"offer": offer}), 200
            
            else:
                    offer = [
                        {"shifts": 100, "price": 100},
                        {"shifts": 200, "price": 160},
                        {"shifts": 300, "price": 300},
                        {"shifts": "unlimited", "price": 500}
                    ]
                    return jsonify({"offer": offer}), 200
            

    @market_placeform.route('/indusersub', methods=['POST'])
    def indusersub():
        data = request.json
        if not data:
            return jsonify({"error": "No data received"}), 400
        
        user_id = data.get("userId")
        job_id = data.get("jobId")

        if user_id and job_id:
            user_data = session.get('induser_data')
            jobposter_userid  = user_data['id']
            shiftdata = shedops.get_requested_recivedShed(job_id , user_id )
            userdatafromdb = userops.get_user(int(user_id))
            reciver_id = user_id
            if userdatafromdb:
                indusersubstot = subinduserop.checksub_detail(jobposter_userid)
                if indusersubstot:
                    recipient_email = user_data['email']
                    recipient_name = user_data['first_name']

                    msg = Message(
                    'Sent Proposal Details',
                    sender='david@shift-ally.com',
                    recipients=[recipient_email])
                    msg.body = (
                        f"Dear {recipient_name},\n\n"
                        "Thank you for your interest in the proposed job shift. Below are the details of the shift for your consideration:\n\n"
                        f"Job Title: {shiftdata['shed_description']}\n"
                        f"Shift Date: {shiftdata['shed_startdate']} - {shiftdata['shed_enddate']}\n"
                        f"Duration: {shiftdata['shed_duration_hours']} hours\n"
                        f"Location: {shiftdata['shed_location']}\n"
                        f"Hourly Rate: ${shiftdata['shed_hourly_rate']}/hour\n"
                        f"Status: {shiftdata['shed_status']}\n\n"
                        f"Job Poster Name: {userdatafromdb.first_name} {userdatafromdb.last_name} \n\n"
                        f"Job Poster Email : {userdatafromdb.email} \n\n"
                        f"Job Poster Phone : {userdatafromdb.phone_number} \n\n"
                        f"Job Poster Address : {userdatafromdb.state} {userdatafromdb.street_address} \n\n"
                        "If these details work for you, please reply to this email to confirm your acceptance. "
                        "Should you have any questions or require further information, feel free to reach out.\n\n"
                        "Looking forward to your response.\n\n"
                        "Best regards,\n"
                        "Yousaf Rafique || Hassan Bilal\n"
                        "ShiftSwap Team"
                    )
                    mail.send(msg)
                    subinduserop.delete_sub(jobposter_userid)
                    return jsonify({"message": "Proposal Sent to the Shift You will recive the email containing all data of shift!"}), 200
                
                else:
                    url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
                    data = {
                        "intent":"CAPTURE",
                        "purchase_units":[
                        {
                            "items":[
                                {
                                    "name":"shifts",
                                    "description":"Green XL",
                                    "quantity":"1",
                                    "unit_amount":{
                                        "currency_code":"USD",
                                        "value":"1.00"
                                    }
                                }
                            ],
                            "amount":{
                                "currency_code":"USD",
                                "value":"1.00",
                                "breakdown":{
                                    "item_total":{
                                        "currency_code":"USD",
                                        "value":"1.00"
                                    }
                                }
                            }
                            
                        } 
                        ],
                        "application_context":{
                            "return_url":"http://127.0.0.1:5000/login/",
                            "cancel_url":"http://127.0.0.1:5000/login/"
                        }
                    }
                

                    response = requests.post(url , json=data , auth=(clientid,secret))
                    order = response.json()
                    transaction_url = order["links"][1]["href"]
                    order_id = json.loads(response.text)["id"]
                    user_subcheck_thread = threading.Thread(target=indrun_userorder_check, args=(order_id , jobposter_userid))
                    user_subcheck_thread.start()
                    return jsonify({"transaction_url": transaction_url}), 200
            
            else:
                return jsonify({"error": "You cannot send a proposal to your own shift!"}), 400

            
    


    
    return market_placeform

