from flask import Blueprint, render_template, session, redirect, url_for


admin_main_routes = Blueprint('admin_main_routes', __name__)


@admin_main_routes.route('/Admin_dashboad')
def Admin_home_page():
    return render_template('Admindashboardtemp/admindash_home.html')

@admin_main_routes.route('/admin-user-data')
def admin_user_data():
    return render_template('Admindashboardtemp/admin_userdata.html')

@admin_main_routes.route('/admin-setting')
def admin_setting():
    return render_template('Admindashboardtemp/admin_setting.html')

@admin_main_routes.route('/admin-home')
def admin_home():
    return render_template('Admindashboardtemp/admin_home.html')

@admin_main_routes.route('/admin-aboutus')
def admin_aboutus():
    return render_template('Admindashboardtemp/admin_aboutus.html')

@admin_main_routes.route('/admin-subs')
def admin_subs():
    return render_template('Admindashboardtemp/admin_subs.html')

@admin_main_routes.route('/admin-contact')
def admin_contact():
    return render_template('Admindashboardtemp/admin_contact.html')