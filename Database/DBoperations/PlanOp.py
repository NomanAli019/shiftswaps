import sys
import os

# # Dynamically add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from Database.DBmodules.models import Session, Subscriptions
from Database.DBoperations.SubrciOp import SubscriptionOp
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import requests

subs = SubscriptionOp()

subs.update_Sub(1, 1)


# # Add the parent directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# # Now import
from Database.DBmodules.models import Session, SubPlandetails

class Plans:
    def __init__(self):
        self.session = Session()

    def insert_plan(self , planid):
        plansdata = SubPlandetails(plan_id = planid )
        self.session.add(plansdata)
        self.session.commit()
        self.session.close()

    def get_plan(self  , id):
        shift_reqdata = self.session.query(SubPlandetails).filter(SubPlandetails.id == id).first()

        return shift_reqdata


# PayPal Sandbox API credentials
username = "AZunznb2FmgCOevl-v0LrN3N3DRuCW9-tFJPNSvUm4Qzbay0-kGJpB-z3wO4eztqa8koB-cVSkRKSpZ8"

password = "EGXStnGb63SQT-PS9xVUErE2MfppMY6qqTOjnC-N9Vw6eWS4zAwXgA8hWLyAeg0ylW_4bVr19y5cbOwg"
planobj = Plans()

def create_product():
    url = "https://api-m.sandbox.paypal.com/v1/catalogs/products"

    product_data = {
        "name": "ShiftAlly Subscription",
        "description": "Subscription product for Shift Ally",
        "type": "SERVICE",
        "category": "SOFTWARE"
    }
    response = requests.post(url, json=product_data, auth=(username, password))
    if response.status_code == 201:
        product_id = response.json()["id"]
        print("Product created successfully:", product_id)
        return product_id
    else:
        print("Error creating product:", response.text)
        return None

# Step 2: Create a Plan
def create_plan(product_id):
    url = "https://api-m.sandbox.paypal.com/v1/billing/plans"
    plan_data = {
        "product_id": product_id,
        "name": "Basic Plan",
        "description": "Monthly subscription plan",
        "billing_cycles": [
            {
                "frequency": {
                    "interval_unit": "MONTH",
                    "interval_count": 1
                },
                "tenure_type": "REGULAR",
                "sequence": 1,
                "total_cycles": 12,
                "pricing_scheme": {
                    "fixed_price": {
                        "value": "100.00",
                        "currency_code": "USD"
                    }
                }
            }
        ],
        "payment_preferences": {
            "auto_bill_outstanding": True,
            "setup_fee": {
                "value": "0",
                "currency_code": "USD"
            },
            "setup_fee_failure_action": "CANCEL",
            "payment_failure_threshold": 3
        }
    }
    response = requests.post(url, json=plan_data, auth=(username, password))
    if response.status_code == 201:
        plan_id = response.json()["id"]
        print("Plan created successfully:", plan_id)
        return plan_id
    else:
        print("Error creating plan:", response.text)
        return None

def create_plan2(product_id):
    url = "https://api-m.sandbox.paypal.com/v1/billing/plans"
    plan_data = {
        "product_id": product_id,
        "name": "Basic Plan",
        "description": "Monthly subscription plan",
        "billing_cycles": [
            {
                "frequency": {
                    "interval_unit": "MONTH",
                    "interval_count": 1
                },
                "tenure_type": "REGULAR",
                "sequence": 1,
                "total_cycles": 12,
                "pricing_scheme": {
                    "fixed_price": {
                        "value": "160.00",
                        "currency_code": "USD"
                    }
                }
            }
        ],
        "payment_preferences": {
            "auto_bill_outstanding": True,
            "setup_fee": {
                "value": "0",
                "currency_code": "USD"
            },
            "setup_fee_failure_action": "CANCEL",
            "payment_failure_threshold": 3
        }
    }
    response = requests.post(url, json=plan_data, auth=(username, password))
    if response.status_code == 201:
        plan_id = response.json()["id"]
        print("Plan created successfully:", plan_id)
        return plan_id
    else:
        print("Error creating plan:", response.text)
        return None

def create_plan3(product_id):
    url = "https://api-m.sandbox.paypal.com/v1/billing/plans"
    plan_data = {
        "product_id": product_id,
        "name": "Basic Plan",
        "description": "Monthly subscription plan",
        "billing_cycles": [
            {
                "frequency": {
                    "interval_unit": "MONTH",
                    "interval_count": 1
                },
                "tenure_type": "REGULAR",
                "sequence": 1,
                "total_cycles": 12,
                "pricing_scheme": {
                    "fixed_price": {
                        "value": "200.00",
                        "currency_code": "USD"
                    }
                }
            }
        ],
        "payment_preferences": {
            "auto_bill_outstanding": True,
            "setup_fee": {
                "value": "0",
                "currency_code": "USD"
            },
            "setup_fee_failure_action": "CANCEL",
            "payment_failure_threshold": 3
        }
    }
    response = requests.post(url, json=plan_data, auth=(username, password))
    if response.status_code == 201:
        plan_id = response.json()["id"]
        print("Plan created successfully:", plan_id)
        return plan_id
    else:
        print("Error creating plan:", response.text)
        return None


# Workflow
product_id = create_product()
if product_id:
    plan_id = create_plan(product_id)
    plan_id2 = create_plan2(product_id)
    plan_id3 = create_plan3(product_id)

    planobj.insert_plan(plan_id)
    planobj.insert_plan(plan_id2)
    planobj.insert_plan(plan_id3)

    print("both plan created and saved to database successfully !!")

