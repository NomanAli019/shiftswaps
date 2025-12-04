from flask import Blueprint, request, redirect, url_for, session, render_template , flash , session
from Database.DBoperations.SheduleOp import Sheduling
from Routes.market_place import shitsrequests , sentShedreq
from flask import jsonify
from datetime import datetime
sheduling_form = Blueprint('sheduling_form' , __name__)

sheduling = Sheduling()

@sheduling_form.route('/submit_shdedule' , methods=['POST'])
def get_sheduling_date():
    user_data = session.get('user_data')
    user_id = user_data['id']
    shed_strt_date = request.form.get('start_date')
    shed_end_date = request.form.get('end_date')
    shed_location = request.form.get('location')
    shed_hourly_rate = request.form.get('hourly_rate')
    shed_description = request.form.get('description')
    shed_status = request.form.get('status')
    start_datetime = datetime.strptime(shed_strt_date, '%Y-%m-%dT%H:%M')
    end_datetime = datetime.strptime(shed_end_date, '%Y-%m-%dT%H:%M')
    duration_in_hours = (end_datetime - start_datetime).total_seconds() / 3600
    duration = f"{duration_in_hours:.2f}"
    
   
    sheduling.insert_shedule(user_id, start_datetime , end_datetime,duration , shed_location , shed_hourly_rate,shed_status , shed_description)
    
    return redirect(url_for('main_routes.dash_schedule'))


@sheduling_form.route('/UpdatingShedule', methods=['POST'])
def update_sheduling():
    user_data = session.get('user_data')
    user_id = user_data['id']
    data = request.get_json()
    current_shed_id = data.get('job_schedul_id')
    updated_end_date = data.get('date')
    print(updated_end_date)
    
    updated_location = data.get('location')
    updated_hourRate = data.get('hourlyRate')
    updated_sched_status = data.get('scheduleStatus')

    # Perform the update
    sheduling.update_schedule(user_id, current_shed_id, updated_end_date, updated_location, updated_hourRate, updated_sched_status)

    # Return a success response
    return jsonify({'success': True})


@sheduling_form.route('/RemoveShedule' , methods=['POST'])
def removing_job():
    data = request.get_json()
    current_job_id = data.get('record_id')
    user_data = session.get('user_data')
    user_id = user_data['id']
    sheduling.delete_shedule(user_id , current_job_id)

    return jsonify({'success':True})


@sheduling_form.route('/acceptshiftreq', methods=['POST'])
def accepting_shift():
    try:
        data = request.get_json()
        shed_id = data.get('shedule_id')

        # Perform the operations
        shitsrequests.delete_allaccepted(shed_id)
        sentShedreq.delete_allsent(shed_id)
        user_data = session.get('user_data')
        userid = user_data['id']
        sheduling.update_schedule(userid, shed_id, updated_end_date=None, updated_location=None, updated_hourRate=None, updated_sched_status='approved')

        # Return success response
        return jsonify({"message": "Shift request has been accepted successfully."}), 200

    except Exception as e:
        # Log the error and return a failure response
        print(f"Error accepting shift request: {e}")
        return jsonify({"message": "Failed to accept shift request.", "error": str(e)}), 500


@sheduling_form.route('/removeshiftreq' , methods=['POST'])
def decline_shift():
    try:
        data = request.get_json()
        shed_id = data.get('shedule_id')
        senderid = data.get('senderid')
        # rid = data.get('id_id')
        user_data = session.get('user_data')
        userid = user_data['id']

        shitsrequests.delete_specific(shed_id ,userid )
        sentShedreq.delete_specificsent(shed_id , senderid)
        

        return jsonify({"message": "Shift request has been declined  successfully."}), 200





    except Exception as e:
        print(f"Error accepting shift request: {e}")









