from Callbacks.DashboardCallback.ShedulingCallback import ShedOperations

def get_all_job_shedule():
    all_record = ShedOperations.get_allshed()
    if all_record:
        return all_record
    else:
        return None

def get_searched_job_shedule(city , status):
    searched_record = ShedOperations.get_searched(city ,status )
    if searched_record:
        return searched_record
    else:
        return None