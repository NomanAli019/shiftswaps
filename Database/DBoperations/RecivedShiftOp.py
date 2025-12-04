from sqlalchemy.orm import sessionmaker
from Database.DBmodules.models import Session , recivedShift 
from datetime import datetime

class RecivedSheds:
    def __init__(self):
        self.session = Session()

    def insert_recived(self , shed_id  , shed_userid , reciver_id , senderid ):
        new_recivedshit = recivedShift(shed_id = int(shed_id) , shed_userid = int(shed_userid) ,reciver_user_id=int(reciver_id) , sender_id=int(senderid))
        self.session.add(new_recivedshit)
        self.session.commit()
        self.session.close()

    def check_existing_request(self , jobid , reciverid , senderid ):
        try:
            shift_reqdata = self.session.query(recivedShift).filter(recivedShift.shed_id == jobid , recivedShift.reciver_user_id == reciverid , recivedShift.sender_id==senderid).first()
            if shift_reqdata:
                return False
            else:
                return True
        except Exception as e:
            return True

    def delete_recived(self, shed_userid):
        try:
            recived_shift = self.session.query(recivedShift).filter_by(shed_userid=int(shed_userid)).first()

            if recived_shift:
                # Delete the record
                self.session.delete(recived_shift)
                self.session.commit()
                print("Received shift deleted successfully.")
            else:
                print("Received shift not found.")

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            self.session.close()

         
         
    def get_allrecived_shift(self , user_id):
        try:
            shift_reqdata = self.session.query(recivedShift).filter(recivedShift.reciver_user_id == user_id).all()
            if shift_reqdata:
                    result = [
                {
                    "id":shift.id,
                    "shed_id": shift.shed_id,
                    "shed_userid": shift.shed_userid,
                    "reciver_user_id": shift.reciver_user_id,
                    "sender_id":shift.sender_id
                }
                for shift in shift_reqdata
            ]
                    return result
            else:
                return None
        except Exception as e:
            return None

    def delete_allaccepted(self, shedid):
        try:
            self.session.query(recivedShift).filter(recivedShift.shed_id == shedid).delete()
            # Commit the transaction
            self.session.commit()
        except Exception as e:
            # Log or handle the exception if needed
            print(f"An error occurred while deleting records: {e}")
            self.session.rollback()  # Rollback the transaction in case of error
        finally:
            self.session.close()

    def delete_specific(self, shedid , userid):
        try:
            self.session.query(recivedShift).filter(recivedShift.shed_id == shedid , recivedShift.reciver_user_id == userid).delete()
            # Commit the transaction
            self.session.commit()
        except Exception as e:
            # Log or handle the exception if needed
            print(f"An error occurred while deleting records: {e}")
            self.session.rollback()  # Rollback the transaction in case of error
        finally:
            self.session.close()
