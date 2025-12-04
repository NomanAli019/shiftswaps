from flask import Flask ,render_template , send_from_directory 
# render template render the templates 
from flask_sqlalchemy import SQLAlchemy
# Sqllachmy is orm which is called object relational mapping where we map relational db with the object like table as a class and class has an object
import os
from Routes.page_routes import main_routes
from Routes.form_routes import form_route
from Routes.login_authentication import logout_url
from Routes.sheduling_route import sheduling_form
from Routes.admin_pages_route import admin_main_routes
from Routes.admin_home import admin_homeed
from Routes.market_place import create_market_place_blueprint
from Routes.reset_routes import create_reset_blueprint 
from flask_mail import Mail, Message

app = Flask(__name__)


app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'usafrafique6@gmail.com'
app.config['MAIL_PASSWORD'] = 'zlty iasf snme tfin'

mail = Mail(app)

app.secret_key = 'this_is_secret'
app.register_blueprint(main_routes)
app.register_blueprint(form_route)
app.register_blueprint(logout_url)
app.register_blueprint(sheduling_form)
market_placeform = create_market_place_blueprint(mail)
app.register_blueprint(market_placeform)
resetting = create_reset_blueprint(mail)
app.register_blueprint(resetting)
app.register_blueprint(admin_main_routes)
app.register_blueprint(admin_homeed)

@app.route('/video/<filename>')
def serve_video(filename):
    return send_from_directory(os.getcwd(), filename)

@app.route('/demo')
def demo():
    return render_template('Home_pageTemplates/demo.html', video_url='/video/shedemo.mp4')  # Change filename accordingly


@app.route('/transportationsignup')
def transportation_signup():
    return render_template('Home_pageTemplates/transportationsign.html')

@app.route('/healthcaresignup')
def healthcare_transportation_signup():
    return render_template('Home_pageTemplates/healthcaresign.html')

@app.route('/manufacturesignup')
def manufacture_signup():
    return render_template('Home_pageTemplates/manufactsign.html')

@app.route('/retailsignup')
def retail_signup():
    return render_template('Home_pageTemplates/retailsign.html')

@app.route('/hospitalitysignup')
def hospitality_signup():
    return render_template('Home_pageTemplates/hospitalitysign.html')

@app.route('/indiviuser-signup')
def indusersign():
    return render_template('Home_pageTemplates/Induserlogin.html')


app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///user_accounts.db'
db = SQLAlchemy(app)

if __name__ == "__main__":
    # with app.app_context():
    #     thread = threading.Thread(target=start_checking_subscription)
    #     thread.start()

    app.run(debug=False)