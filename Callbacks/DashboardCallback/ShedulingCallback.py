from Database.DBoperations.SheduleOp import Sheduling


ShedOperations = Sheduling()
def sheduling_data(user_id):
    shed_record = ShedOperations.get_sheduling(user_id)

    if shed_record:
        return shed_record
    else:
        return None

