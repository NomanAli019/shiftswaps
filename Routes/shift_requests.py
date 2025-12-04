from Database.DBoperations.RecivedShiftOp import RecivedSheds
from flask import jsonify , session , request 
from Routes.market_place import shitsrequests , sentShedreq
from Routes.sheduling_route import sheduling

def getting_Recived_sheds_request():
    user_data = session.get('user_data')
    all_shifts_data = shitsrequests.get_allrecived_shift(int(user_data['id']))
    if all_shifts_data:
        all_data_req = []
        
        for entry in all_shifts_data:
            rid = entry['id']
            shed_id = entry['shed_id']
            reciver_id = entry['reciver_user_id']
            senderid = entry['sender_id']

            shedD  = sheduling.get_requested_recivedShed(shed_id, reciver_id )
            if shedD:
                shedD['sender_id'] = senderid
                shedD['idd'] = rid
                all_data_req.append(shedD)

        if all_data_req:
            return all_data_req 
        else:
            return None
    else:
        return None

def getting_sent_shiftsreq():
    user_data = session.get('user_data')
    all_sentshift_data = sentShedreq.get_allsent_shift(int(user_data['id']))

    if all_sentshift_data:
        allsent_data_req = []
        for entry2 in all_sentshift_data:
            shed_id2 = entry2['shed_id']
            shed_userid = entry2['shed_userid']
            shedD  = sheduling.get_requested_recivedShed(shed_id2, shed_userid)
            if shedD:
                allsent_data_req.append(shedD)

        if allsent_data_req:
            return allsent_data_req
        else:
            return None
    else:
        return None
    

        

            
        



