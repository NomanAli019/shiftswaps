from flask import Blueprint, request, redirect, url_for, session, render_template , flash 
from flask import jsonify
from Database.DBoperations.UserOp import UserOperations
from Database.DBoperations.InduserOP import IndUserOP
from flask_mail import Message
import random
import string
userops = UserOperations()
indop = IndUserOP()


def create_reset_blueprint(mail):
    resetting = Blueprint('resetting', __name__)

    @resetting.route('/reset_password' , methods=['POST'])
    def reset_password():
        data = request.json
        email = data.get("email")
        userchecker = userops.ch_user(email)
        induserchecker = indop.ch_user(email)
        if userchecker == 0:
            characters = string.ascii_letters + string.digits
            password = ''.join(random.choice(characters) for _ in range(8))
            msg = Message(
            'Sent New Password Details',
            sender='usafrafique6@gmail.com',
            recipients=[email])
            msg.body = (
                f"your new password is {password} \n\n"
                "Best regards,\n"
                "Yousaf Rafique || Hassan Bilal\n"
                "ShiftSwap Team"
            )
            mail.send(msg)
            status = userops.update_password(email , password)
            return jsonify({"success": f"successfully !."}), 200
        
        elif induserchecker==0:
            characters = string.ascii_letters + string.digits
            password = ''.join(random.choice(characters) for _ in range(8))
            msg = Message(
            'Sent New Password Details',
            sender='david@shift-ally.com',
            recipients=[email])
            msg.body = (
                f"your new password is {password} \n\n"
                "Best regards,\n"
                "David\n"
                "Shift Ally Team"
            )
            mail.send(msg)
            status = indop.update_password(email , password)
            return jsonify({"success": f"successfully !."}), 200

        else:
            return jsonify({"error": f"unsuccessfully !."}), 400
            
    return resetting


