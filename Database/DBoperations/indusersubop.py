from Database.DBmodules.models import Session, Inusersub
from datetime import datetime, timedelta

class InusersOperatinos:
    def __init__(self):
        self.session = Session()

    def insert_Sub(self, user_id, sub_type, tn_of_shifts):
    # Create a new subscription record
        plansdata = Inusersub(
            user_id=user_id,
            SubType=sub_type,
            TnOfShifts=tn_of_shifts
        )
        # Add to session and commit
        self.session.add(plansdata)
        self.session.commit()
        self.session.close()

    
    def checksub_detail(self, userid):
        subscription = self.session.query(Inusersub).filter(Inusersub.user_id==userid).first()
        return subscription


    def updated_sub_minus(self , subscriberid):
        subscription = self.session.query(Inusersub).filter_by(user_id=subscriberid).first()
        if subscription:
            subscription.TnOfShifts = subscription.TnOfShifts - 1 
            self.session.commit()




    def update_Sub(self, subscriberid , NofShifts):
        # Find the subscription record by subscriptionid
        subscription = self.session.query(Inusersub).filter_by(user_id=subscriberid).first()

        if subscription:
            # Calculate new end time as 30 days from the current date
            subscription.TnOfShifts = NofShifts
            # new_end_time = datetime.now() + timedelta(days=30)
            # subscription.end_time = new_end_time

            # Commit the changes
            self.session.commit()
            print("Subscription end time updated successfully.")
        else:
            print("Subscription not found.")

        self.session.close()


    def delete_sub(self, userid):
        try:
            deletingsub = self.session.query(Inusersub).filter_by(user_id=userid).first()

            if deletingsub:
                # Delete the record
                self.session.delete(deletingsub)
                self.session.commit()
                print("Received shift deleted successfully.")
            else:
                print("Received shift not found.")

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            self.session.close()

    def get_allsubs(self):
        # Fetch all subscription records from the database
        all_subscriptions = self.session.query(Inusersub).all()
        self.session.close()
        return all_subscriptions

