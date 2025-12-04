from sqlalchemy.orm import sessionmaker
from Database.DBmodules.models import Session , shedule 
from datetime import datetime

class Sheduling:
    def __init__(self):
        self.session = Session()

    def insert_shedule(self , user_id , shed_startdate , shed_enddate , duration,shed_location,shed_hourly_rate,shed_status, shed_description ):
        new_sheduledata = shedule(
            user_id=user_id,
            shed_startdate= shed_startdate,
            shed_enddate = shed_enddate,
            shed_duration = duration,
            shed_location = shed_location ,
            shed_hourly_rate = shed_hourly_rate,
            shed_status = shed_status , 
            shed_description = shed_description
        )
        self.session.add(new_sheduledata)
        self.session.commit()
        self.session.close()
    def get_allshed(self):
        """
        Return available schedules. If the current Flask session contains user_data with a 'city'
        field, only schedules with shed_location exactly matching that city (case-insensitive)
        will be returned and marked as recommended=True. If no city in session, return all available shifts.

        Each item format:
        - id, user_id, shed_startdate, shed_enddate,
        - shed_duration_hours (int), shed_location, shed_hourly_rate,
        - shed_status, shed_description, recommended (bool)

        Returns:
        - list of dicts (may be empty) or None on unexpected error (keeps your original style)
        """
        try:
            # fetch user city from Flask session (safe if called inside request context)
            try:
                from flask import session as flask_session
                user_data = flask_session.get('user_data') or {}
                user_city = user_data.get('city') if isinstance(user_data, dict) else None
                if user_city:
                    user_city = str(user_city).strip().lower()
            except Exception:
                user_city = None

            # query available schedules
            shed_data = self.session.query(shedule).filter(shedule.shed_status == 'available').all()
            if not shed_data:
                return []

            results = []

            for shed in shed_data:
                # parse start/end datetimes safely
                start_dt = None
                end_dt = None
                try:
                    start_dt = datetime.strptime(shed.shed_startdate, '%Y-%m-%d %H:%M:%S')
                except Exception:
                    try:
                        start_dt = datetime.fromisoformat(shed.shed_startdate)
                    except Exception:
                        start_dt = None
                try:
                    end_dt = datetime.strptime(shed.shed_enddate, '%Y-%m-%d %H:%M:%S')
                except Exception:
                    try:
                        end_dt = datetime.fromisoformat(shed.shed_enddate)
                    except Exception:
                        end_dt = None

                # formatted dates (fallback to raw string)
                formatted_start_date = start_dt.strftime('%b %d, %Y') if start_dt else str(shed.shed_startdate)
                formatted_end_date = end_dt.strftime('%b %d, %Y') if end_dt else str(shed.shed_enddate)

                # compute duration hours: prefer numeric stored duration, else compute from datetimes
                duration_hours = None
                try:
                    duration_hours = int(float(shed.shed_duration))
                except Exception:
                    duration_hours = None

                if duration_hours is None and start_dt and end_dt:
                    try:
                        secs = (end_dt - start_dt).total_seconds()
                        duration_hours = round(secs / 3600)
                    except Exception:
                        duration_hours = 0

                try:
                    duration_hours = int(duration_hours)
                except Exception:
                    duration_hours = 0

                shed_location_val = shed.shed_location if shed.shed_location is not None else ""
                shed_location_str = str(shed_location_val).strip()
                shed_location_lower = shed_location_str.lower()

                # decide whether to include this shed based on user_city
                include_shed = True
                is_recommended = False
                if user_city:
                    # only include if exact (case-insensitive) match
                    if shed_location_lower == user_city:
                        include_shed = True
                        is_recommended = True
                    else:
                        include_shed = False

                if not include_shed:
                    continue

                shed_dict = {
                    'id': shed.id,
                    'user_id': shed.user_id,
                    'shed_startdate': formatted_start_date,
                    'shed_enddate': formatted_end_date,
                    'shed_duration_hours': duration_hours,
                    'shed_location': shed_location_str,
                    'shed_hourly_rate': shed.shed_hourly_rate,
                    'shed_status': shed.shed_status,
                    'shed_description': shed.shed_description,
                    'recommended': is_recommended,
                    '_start_dt': start_dt  # internal use for sorting
                }

                results.append(shed_dict)

            # sort results by start datetime (None goes to end)
            def _sort_key(item):
                dt = item.get('_start_dt')
                return dt if dt is not None else datetime.max

            results.sort(key=_sort_key)

            # remove internal sort key before returning
            for item in results:
                item.pop('_start_dt', None)

            return results

        except Exception as e:
            print(e)
            return None

    # def get_allshed(self):
    #     try:
    #         shed_data = self.session.query(shedule).filter(shedule.shed_status == 'available').all()

    #         if shed_data:
    #             shed_data_list = []
    #             for shed in shed_data:
    #                 # Calculate the duration in hours

    #                 # Create the dictionary for this schedule
    #                 start_datetime = datetime.strptime(shed.shed_startdate, '%Y-%m-%d %H:%M:%S')
    #                 end_datetime = datetime.strptime(shed.shed_enddate, '%Y-%m-%d %H:%M:%S')

    #                 formatted_start_date = start_datetime.strftime('%b %d, %Y')
    #                 formatted_end_date = end_datetime.strftime('%b %d, %Y')
    #                 shed_dict = {
    #                     'id': shed.id,
    #                     'user_id': shed.user_id,
    #                     'shed_startdate': formatted_start_date,
    #                     'shed_enddate': formatted_end_date,
    #                     'shed_duration_hours': shed.shed_duration,  # Add the duration to the dictionary
    #                     'shed_location': shed.shed_location,
    #                     'shed_hourly_rate': shed.shed_hourly_rate,
    #                     'shed_status': shed.shed_status,
    #                     'shed_description': shed.shed_description
    #                 }
    #                 shed_data_list.append(shed_dict)
    #             return shed_data_list


    #     except Exception as e:
    #         print(e)
    #         return None


    def get_searched(self, city , status):
        try:
            if city and status:
                shed_data = self.session.query(shedule).filter(shedule.shed_location == city , shedule.shed_status == status).all()
            elif city:
                shed_data = self.session.query(shedule).filter(shedule.shed_location == city ).all()
            elif status:
                shed_data = self.session.query(shedule).filter(shedule.shed_status == status).all()

            if shed_data:
                shed_data_list = []
                for shed in shed_data:
                    start_datetime = datetime.strptime(shed.shed_startdate, '%Y-%m-%d %H:%M:%S')
                    end_datetime = datetime.strptime(shed.shed_enddate, '%Y-%m-%d %H:%M:%S')

                    formatted_start_date = start_datetime.strftime('%b %d, %Y')
                    formatted_end_date = end_datetime.strftime('%b %d, %Y')
                    shed_dict = {
                        'id': shed.id,
                        'user_id': shed.user_id,
                        'shed_startdate': formatted_start_date,
                        'shed_enddate': formatted_end_date,
                        'shed_duration_hours': shed.shed_duration,  # Add the duration to the dictionary
                        'shed_location': shed.shed_location,
                        'shed_hourly_rate': shed.shed_hourly_rate,
                        'shed_status': shed.shed_status,
                        'shed_description': shed.shed_description
                    }
                    shed_data_list.append(shed_dict)
                return shed_data_list
            
        except Exception as e:
            print(e)
            return None


    def get_requested_recivedShed(self, shedid , userid):
        try:
            # Fetch data based on the provided userid and shedid
            if userid and shedid:
                shed_data = self.session.query(shedule).filter(shedule.id == shedid,shedule.user_id == userid).all()
                if shed_data:
                    # shed_data_list = []
                    for shed in shed_data:
                        start_datetime = datetime.strptime(shed.shed_startdate, '%Y-%m-%d %H:%M:%S')
                        end_datetime = datetime.strptime(shed.shed_enddate, '%Y-%m-%d %H:%M:%S')

                        formatted_start_date = start_datetime.strftime('%b %d, %Y')
                        formatted_end_date = end_datetime.strftime('%b %d, %Y')
                        shed_dict = {
                            'id': shed.id,
                            'user_id': shed.user_id,
                            'shed_startdate': formatted_start_date,
                            'shed_enddate': formatted_end_date,
                            'shed_duration_hours': shed.shed_duration,  # Add the duration to the dictionary
                            'shed_location': shed.shed_location,
                            'shed_hourly_rate': shed.shed_hourly_rate,
                            'shed_status': shed.shed_status,
                            'shed_description': shed.shed_description
                        }
                        
                    return shed_dict
                else:
                    return None
            
                
        except Exception as e:
            print(e)
            return None



    def get_sheduling(self, user_id):
        try:
            shed_data = self.session.query(shedule).filter(shedule.user_id == user_id).all()
            if shed_data:
                shed_data_list = []
                for shed in shed_data:
                    start_datetime = datetime.strptime(shed.shed_startdate, '%Y-%m-%d %H:%M:%S')
                    end_datetime = datetime.strptime(shed.shed_enddate, '%Y-%m-%d %H:%M:%S')

                    formatted_start_date = start_datetime.strftime('%b %d, %Y')
                    formatted_end_date = end_datetime.strftime('%b %d, %Y')

                    shed_dict = {
                        'id': shed.id,
                        'user_id': shed.user_id,
                        'shed_startdate': formatted_start_date,
                        'shed_enddate': formatted_end_date,
                        'shed_location': shed.shed_location,
                        'shed_hourly_rate': shed.shed_hourly_rate,
                        'shed_status': shed.shed_status,
                        'shed_description': shed.shed_description
                    }
                    shed_data_list.append(shed_dict)

                return shed_data_list
            else:
                return None
        except Exception as e:
            return None
            
    def update_schedule(self, user_id, current_shed_id, updated_end_date, updated_location, updated_hourRate, updated_sched_status):
    
        schedule_to_update = self.session.query(shedule).filter_by(id=current_shed_id, user_id=user_id).first()
        
        if schedule_to_update:
            
            if updated_end_date:
                
                
                schedule_to_update.shed_enddate = datetime.strptime(updated_end_date, '%Y-%m-%dT%H:%M')
                
                start_datetime = datetime.strptime(schedule_to_update.shed_startdate, '%Y-%m-%d %H:%M:%S')
                # end_datetime = datetime.strptime(schedule_to_update.shed_enddate, '%Y-%m-%d %H:%M:%S')
                duration_in_seconds = (schedule_to_update.shed_enddate - start_datetime).total_seconds()
                duration_in_hours = round(duration_in_seconds / 3600)
                schedule_to_update.shed_duration = duration_in_hours

            if updated_location:
                schedule_to_update.shed_location = updated_location
            if updated_hourRate:
                schedule_to_update.shed_hourly_rate = updated_hourRate
            if updated_sched_status:
                schedule_to_update.shed_status = updated_sched_status
  
            self.session.commit()
        else:
            print("No matching schedule found for the given user and schedule ID.")
        self.session.close()

    def delete_shedule(self, user_id, job_id):
        try:
            schedule_to_delete = self.session.query(shedule).filter_by(user_id=user_id, id=job_id).first()

            if not schedule_to_delete:
                print(f"No schedule found with user_id={user_id} and job_id={job_id}.")
                return False  
            self.session.delete(schedule_to_delete)
            self.session.commit()
            print(f"Schedule with user_id={user_id} and job_id={job_id} successfully deleted.")
            return True  # Indicate success
        except Exception as e:
            self.session.rollback()
            print(f"An error occurred while deleting the schedule: {e}")
            return False  # Indicate failure
        finally:
            self.session.close()



