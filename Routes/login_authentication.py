from flask import Blueprint , request , render_template , session , url_for , redirect , make_response

logout_url = Blueprint('logout_url' , __name__)

@logout_url.route('/logout')
def logout_user():
    session.clear()
    
    # Create a response object
    response = make_response(redirect(url_for('main_routes.login_page')))
    
    # Set headers to prevent the page from being cached
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'  # Older HTTP/1.0 caches
    response.headers['Expires'] = '0'  # Make sure the page expires immediately
    
    return response

