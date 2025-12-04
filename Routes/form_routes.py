from flask import Blueprint, request, redirect, url_for, session, render_template , flash
import threading
from Callbacks.Paypalcallbacks.checksubsStatus import run_usersub_check
from Callbacks.Paypalcallbacks.renewsubstt import renew_run_usersub_check
import requests
from Database.DBoperations.UserOp import UserOperations
from flask import jsonify
# Define a blueprint for form routes
import json
from Callbacks.keys import clientid , secret
from Database.DBoperations.InduserOP import IndUserOP
form_route = Blueprint('form_route', __name__)

user_operations = UserOperations()
induser_operations = IndUserOP()


@form_route.route('/indsubmit', methods=['POST'])
def indsubmit():
    # Extract form data
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    phone_number = request.form.get('phone_number')
    street_address = request.form.get('street_address')
    city = request.form.get('city_name')
    state = request.form.get('state_name')
    zip_code = request.form.get('zipcode')
    password = request.form.get('password')

    # Check if the user already exists
    if induser_operations.ch_user(email) == 0:
        return jsonify({"status": "error", "message": "User with this email already exists."})
    elif user_operations.ch_user(email) == 0:
        return jsonify({"status": "error", "message": "User with this email already exists."})

    # Insert the new user
    result = induser_operations.insert_user(first_name, last_name, email, phone_number,
                                            street_address, city, state, zip_code, password)
    
    if result == 1:
        return jsonify({"status": "success", "message": "User added successfully.", "redirect": "/login"})
    else:
        return jsonify({"status": "error", "message": "Error inserting user."})





@form_route.route('/submit', methods=['POST'])
def submit():
    # Retrieve form data
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    phone_number = request.form.get('phone_number')
    street_address = request.form.get('street_address')
    city = request.form.get('city_name')
    state = request.form.get('state_name')
    zip_code = request.form.get('zipcode')
    company = request.form.get('company_name')
    shift = request.form.get('staffing_agency')
    password = request.form.get('password')

    return render_template('Home_pageTemplates/user_data.html' , first_name=first_name ,last_name=last_name , email=email, phone_number=phone_number,street_address=street_address,city=city,state=state,zip_code=zip_code,company=company , shift=shift,password=password )

@form_route.route('/renewsub' , methods=['POST'])
def renewsub():
    try:
        data = request.get_json()
        subscription_amount = data.get('subscription_amount')
        user_data = session.get('user_data')
        userid = user_data['id']
        if int(subscription_amount) == 100:
            url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
            datatr = {
                    "intent":"CAPTURE",
                    "purchase_units":[
                    {
                        "items":[
                            {
                                "name":"100 Shifts",
                                "description":"Green XL",
                                "quantity":"1",
                                "unit_amount":{
                                    "currency_code":"USD",
                                    "value":"100.00"
                                }
                            }
                        ],
                        "amount":{
                            "currency_code":"USD",
                            "value":"100.00",
                            "breakdown":{
                                "item_total":{
                                    "currency_code":"USD",
                                    "value":"100.00"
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
            response = requests.post(url , json=datatr , auth=(clientid,secret))
            order = response.json()
            transaction_url = order["links"][1]["href"]
            order_id = json.loads(response.text)["id"]
            if response.status_code == 201:
                user_subcheck_thread = threading.Thread(target=renew_run_usersub_check, args=(order_id, userid ,  100))
                user_subcheck_thread.start()
                return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
            else:
                print("Error creating subscription:", response.text)
        elif int(subscription_amount) == 160:
            url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
            datatr = {
                    "intent":"CAPTURE",
                    "purchase_units":[
                    {
                        "items":[
                            {
                                "name":"200 Shifts",
                                "description":"Green XL",
                                "quantity":"1",
                                "unit_amount":{
                                    "currency_code":"USD",
                                    "value":"160.00"
                                }
                            }
                        ],
                        "amount":{
                            "currency_code":"USD",
                            "value":"160.00",
                            "breakdown":{
                                "item_total":{
                                    "currency_code":"USD",
                                    "value":"160.00"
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
            response = requests.post(url , json=datatr , auth=(clientid,secret))
            order = response.json()
            transaction_url = order["links"][1]["href"]
            order_id = json.loads(response.text)["id"]
            if response.status_code == 201:
                user_subcheck_thread = threading.Thread(target=renew_run_usersub_check, args=(order_id, userid ,  200))
                user_subcheck_thread.start()
                return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
            else:
                print("Error creating subscription:", response.text)

        elif int(subscription_amount) == 300:
            url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
            datatr = {
                    "intent":"CAPTURE",
                    "purchase_units":[
                    {
                        "items":[
                            {
                                "name":"300 Shifts",
                                "description":"Green XL",
                                "quantity":"1",
                                "unit_amount":{
                                    "currency_code":"USD",
                                    "value":"300.00"
                                }
                            }
                        ],
                        "amount":{
                            "currency_code":"USD",
                            "value":"300.00",
                            "breakdown":{
                                "item_total":{
                                    "currency_code":"USD",
                                    "value":"300.00"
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
            response = requests.post(url , json=datatr , auth=(clientid,secret))
            order = response.json()
            transaction_url = order["links"][1]["href"]
            order_id = json.loads(response.text)["id"]
            if response.status_code == 201:
                user_subcheck_thread = threading.Thread(target=renew_run_usersub_check, args=(order_id, userid ,  300))
                user_subcheck_thread.start()
                return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
            else:
                print("Error creating subscription:", response.text)

        elif int(subscription_amount) == 500:
            url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
            datatr = {
                    "intent":"CAPTURE",
                    "purchase_units":[
                    {
                        "items":[
                            {
                                "name":"Unlimited Shifts",
                                "description":"Green XL",
                                "quantity":"1",
                                "unit_amount":{
                                    "currency_code":"USD",
                                    "value":"500.00"
                                }
                            }
                        ],
                        "amount":{
                            "currency_code":"USD",
                            "value":"500.00",
                            "breakdown":{
                                "item_total":{
                                    "currency_code":"USD",
                                    "value":"500.00"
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
            response = requests.post(url , json=datatr , auth=(clientid,secret))
            order = response.json()
            transaction_url = order["links"][1]["href"]
            order_id = json.loads(response.text)["id"]
            if response.status_code == 201:
                user_subcheck_thread = threading.Thread(target=renew_run_usersub_check, args=(order_id, userid ,  100000))
                user_subcheck_thread.start()
                return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
            else:
                print("Error creating subscription:", response.text)





    except Exception as e:
        print(e)
    
  
@form_route.route('/login_check', methods=['POST'])
def loging_in():
    email = request.form.get('emaillogin')
    password = request.form.get('passwordlogin')
    userchecking = user_operations.check_user(email, password)
    induserchecking = induser_operations.check_user(email , password)
    if userchecking:
        # Store user information in the session
        session['user_id'] = userchecking['id']
        session['email'] = userchecking['email']
        session['user_data'] = {
            "id": userchecking['id'],
            "first_name": userchecking['first_name'],
            "last_name": userchecking['last_name'],
            "email": userchecking['email'],
            "phone_number": userchecking['phone_number'],
            "street_address": userchecking['street_address'],
            "city": userchecking['city'],
            "state": userchecking['state'],
            "zip_code": userchecking['zip_code'],
            "company": userchecking['company'],
            "shift": userchecking['shift'],
        }
        
        # Redirect to dashboard
        return redirect(url_for('main_routes.dash_home'))
    
    elif induserchecking:
        session['induser_id'] = induserchecking['id']
        session['indemail'] = induserchecking['email']
        session['induser_data'] = {
            "id": induserchecking['id'],
            "first_name": induserchecking['first_name'],
            "last_name": induserchecking['last_name'],
            "email": induserchecking['email'],
            "phone_number": induserchecking['phone_number'],
            "street_address": induserchecking['street_address'],
            "city": induserchecking['city'],
            "state": induserchecking['state'],
            "zip_code": induserchecking['zip_code'],
        }
        
        # Redirect to dashboard
        return redirect(url_for('main_routes.ind_dash_home'))



    else:
        flash('Incorrect email or password', 'error')  # Flash an error message
        return redirect(url_for('main_routes.login_page'))

@form_route.route('/confirm' , methods=['POST'])
def confirmation():
    try:
        data = request.json
        if data:
            fname = data.get('first_name')
            lname = data.get('last_name')
            email = data.get('email')
            phone_number = data.get('phone_number')
            streetadd = data.get('street_address')
            city = data.get('city')
            state = data.get('state')
            zip_code = data.get('zip_code')
            company = data.get('company')
            shift = data.get('shift')
            password = data.get('password')
            package = data.get('subscription_amount') 
            if 1 == user_operations.ch_user(email) and 1 == induser_operations.ch_user(email):
                if package  == 100:
                    url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
                    datatr = {
                                "intent":"CAPTURE",
                                "purchase_units":[
                                {
                                    "items":[
                                        {
                                            "name":"100 Shifts",
                                            "description":"Green XL",
                                            "quantity":"1",
                                            "unit_amount":{
                                                "currency_code":"USD",
                                                "value":"100.00"
                                            }
                                        }
                                    ],
                                    "amount":{
                                        "currency_code":"USD",
                                        "value":"100.00",
                                        "breakdown":{
                                            "item_total":{
                                                "currency_code":"USD",
                                                "value":"100.00"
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
                    response = requests.post(url , json=datatr , auth=(clientid,secret))
                    order = response.json()
                    print(order)
                    transaction_url = order["links"][1]["href"]
                    order_id = json.loads(response.text)["id"]
                    if response.status_code == 201:
                       
                        user_subcheck_thread = threading.Thread(target=run_usersub_check, args=(order_id, data , 'limited' , 100))
                        user_subcheck_thread.start()
                        return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
                    else:
                        print("Error creating subscription:", response.text) 

                elif package == 160:
                    # plandata = planobj.get_plan(2)
                    # planid = plandata.plan_id
                    # url = "https://api-m.paypal.com/v1/billing/subscriptions"
                    # subscription_data = {
                    #     "plan_id": planid,
                    #     "application_context": {
                    #         "brand_name": "Shift Ally",
                    #         "locale": "en-US",
                    #         "shipping_preference": "SET_PROVIDED_ADDRESS",
                    #         "user_action": "SUBSCRIBE_NOW",
                    #         "return_url": "http://shift-ally.com/login",
                    #         "cancel_url": "http://shift-ally.com/"
                    #     },
                    #     "subscriber": {
                    #         "name": {
                    #             "given_name": fname,
                    #             "surname": lname
                    #         },
                    #         "email_address": email
                    #     }
                    # }
                    # response = requests.post(url, json=subscription_data, auth=(clientid, secret))
                    url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
                    datatr = {
                                "intent":"CAPTURE",
                                "purchase_units":[
                                {
                                    "items":[
                                        {
                                            "name":"200 Shifts",
                                            "description":"Green XL",
                                            "quantity":"1",
                                            "unit_amount":{
                                                "currency_code":"USD",
                                                "value":"160.00"
                                            }
                                        }
                                    ],
                                    "amount":{
                                        "currency_code":"USD",
                                        "value":"160.00",
                                        "breakdown":{
                                            "item_total":{
                                                "currency_code":"USD",
                                                "value":"160.00"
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
                    response = requests.post(url , json=datatr , auth=(clientid,secret))
                    order = response.json()
                    transaction_url = order["links"][1]["href"]
                    order_id = json.loads(response.text)["id"]
                    if response.status_code == 201:
                        # subscription = response.json()
                        # subscription_id = subscription["id"]
                        # subscription_url = subscription["links"][0]["href"]
                        # print("subscription id " , subscription_id)
                        # print("Approval URL:", subscription_url)
                        user_subcheck_thread = threading.Thread(target=run_usersub_check, args=(order_id, data , 'limited' , 200))
                        user_subcheck_thread.start()
                        return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
                    else:
                        print("Error creating subscription:", response.text) 

                elif package == 300:
                    # plandata = planobj.get_plan(3)
                    # planid = plandata.plan_id
                    # url = "https://api-m.paypal.com/v1/billing/subscriptions"
                    # subscription_data = {
                    #     "plan_id": planid,
                    #     "application_context": {
                    #         "brand_name": "Shift Ally",
                    #         "locale": "en-US",
                    #         "shipping_preference": "SET_PROVIDED_ADDRESS",
                    #         "user_action": "SUBSCRIBE_NOW",
                    #         "return_url": "http://shift-ally.com/login",
                    #         "cancel_url": "http://shift-ally.com/"
                    #     },
                    #     "subscriber": {
                    #         "name": {
                    #             "given_name": fname,
                    #             "surname": lname
                    #         },
                    #         "email_address": email
                    #     }
                    # }
                    # response = requests.post(url, json=subscription_data, auth=(clientid, secret))
                    url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
                    datatr = {
                                "intent":"CAPTURE",
                                "purchase_units":[
                                {
                                    "items":[
                                        {
                                            "name":"upto 300 shifts",
                                            "description":"Green XL",
                                            "quantity":"1",
                                            "unit_amount":{
                                                "currency_code":"USD",
                                                "value":"300.00"
                                            }
                                        }
                                    ],
                                    "amount":{
                                        "currency_code":"USD",
                                        "value":"300.00",
                                        "breakdown":{
                                            "item_total":{
                                                "currency_code":"USD",
                                                "value":"300.00"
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
                    response = requests.post(url , json=datatr , auth=(clientid,secret))
                    order = response.json()
                    transaction_url = order["links"][1]["href"]
                    order_id = json.loads(response.text)["id"]
                    if response.status_code == 201:
                        # subscription = response.json()
                        # subscription_id = subscription["id"]
                        # subscription_url = subscription["links"][0]["href"]
                        # print("subscription id " , subscription_id)
                        # print("Approval URL:", subscription_url)
                        user_subcheck_thread = threading.Thread(target=run_usersub_check, args=(order_id, data , 'limited' , 300))
                        user_subcheck_thread.start()
                        return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
                    else:
                        print("Error creating subscription:", response.text) 

                elif package == 500:

                    url = 'https://api-m.sandbox.paypal.com/v2/checkout/orders'
                    datatr = {
                                "intent":"CAPTURE",
                                "purchase_units":[
                                {
                                    "items":[
                                        {
                                            "name":"Unlimited shifts",
                                            "description":"Green XL",
                                            "quantity":"1",
                                            "unit_amount":{
                                                "currency_code":"USD",
                                                "value":"500.00"
                                            }
                                        }
                                    ],
                                    "amount":{
                                        "currency_code":"USD",
                                        "value":"500.00",
                                        "breakdown":{
                                            "item_total":{
                                                "currency_code":"USD",
                                                "value":"500.00"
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
                    response = requests.post(url , json=datatr , auth=(clientid,secret))
                    order = response.json()
                    transaction_url = order["links"][1]["href"]
                    order_id = json.loads(response.text)["id"]
                    if response.status_code == 201:
                    
                        user_subcheck_thread = threading.Thread(target=run_usersub_check, args=(order_id, data , 'unlimited' , 100000))
                        user_subcheck_thread.start()
                        return jsonify({'subscription_url': transaction_url, 'message': 'Subscription created successfully!'}), 200
                        
                    else:
                        print("Error creating subscription:", response.text) 

                else:
                    user_insertion = user_operations.insert_user(fname, lname , email , phone_number , streetadd , city  
                                , state , zip_code , company , shift , password )
        
                    if user_insertion == 0:
                        return jsonify({'Error': 'User Already Exists !'}), 400
                    else:
                        return jsonify({'redirect': '/login'})
            else:
                return jsonify({'Error': 'User Already Exists !'}), 400



        return jsonify({'message': 'Data received successfully!'}), 200
    


    except Exception as e:
        return jsonify({'Error':'Sending Data error '})    
    
    



