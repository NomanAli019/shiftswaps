from sqlalchemy.orm import sessionmaker
from Database.DBmodules.models import Session , sentShifts 
from datetime import datetime


class SentShedRequest:
    def __init__(self):
        self.session  = Session()

    def insert_sent(self , shedid , userid , senderid):
        new_sentrequest = sentShifts(shed_id = int(shedid) , shed_userid = int(userid) ,sender_id=int(senderid))
        self.session.add(new_sentrequest)
        self.session.commit()
        self.session.close()
    
    def get_allsent_shift(self , user_id):
        try:
            shift_reqdata = self.session.query(sentShifts).filter(sentShifts.sender_id == user_id).all()
            if shift_reqdata:
                    result = [
                {
                    "shed_id": shift.shed_id,
                    "shed_userid": shift.shed_userid,
                    "sender_user_id": shift.sender_id
                }
                for shift in shift_reqdata
            ]
                    return result
            else:
                return None
        except Exception as e:
            return None
        
    def delete_allsent(self, shedid):
        try:
            self.session.query(sentShifts).filter(sentShifts.shed_id == shedid).delete()
            # Commit the transaction
            self.session.commit()
        except Exception as e:
            # Log or handle the exception if needed
            print(f"An error occurred while deleting records: {e}")
            self.session.rollback()  # Rollback the transaction in case of error
        finally:
            self.session.close()

    def delete_specificsent(self, shedid , senderid ):
        try:
            self.session.query(sentShifts).filter(sentShifts.shed_id == shedid , sentShifts.sender_id == senderid).delete()
            # Commit the transaction
            self.session.commit()
        except Exception as e:
            # Log or handle the exception if needed
            print(f"An error occurred while deleting records: {e}")
            self.session.rollback()  # Rollback the transaction in case of error
        finally:
            self.session.close()

    