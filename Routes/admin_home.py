from flask import Flask, request, jsonify
import os
from flask import Blueprint
from werkzeug.utils import secure_filename  # For safe file uploads
from Database.DBAdminOp.homeop import AdminHomeOp

adminhomeop = AdminHomeOp()
admin_homeed = Blueprint('admin_homeed', __name__)

# Define the upload folder inside the static directory
UPLOAD_FOLDER = "static/images/HomeImages"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@admin_homeed.route('/homesec1_update_content', methods=["POST"])
def homesec1_update_content():
    try:
        # Get form data (use None for empty fields)
        need_assistance = request.form.get("need_assistance") or None
        solve_problem = request.form.get("solve_problem") or None
        description = request.form.get("description") or None
        demo_text = request.form.get("demo_text") or None
        user_text = request.form.get("user_text") or None
        print("we here ")
        # Handle file upload
        image = request.files.get("image")
        image_path = None
        if image and image.filename:
            filename = secure_filename(image.filename)  # Prevents security issues
            image_path = os.path.join(UPLOAD_FOLDER, filename)
            image.save(image_path)
            image_path = f"/{image_path}"  # Convert to accessible static path
        if adminhomeop.check_homedata_exists(1):
            adminhomeop.update_homedata(need_assistance  , description , demo_text ,user_text , image_path)
        else:
            adminhomeop.insert_homedata(need_assistance  , description , demo_text ,user_text , image_path)
        # Response data
        response_data = {
            "need_assistance": need_assistance,
            "solve_problem": solve_problem,
            "description": description,
            "demo_text": demo_text,
            "user_text": user_text,
            "image_path": image_path,
        }

        return jsonify({"message": "Content updated successfully!", "data": response_data}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@admin_homeed.route('/homesec2_update_content', methods=["POST"])
def homesec2_update_content():
    try:
        # Get form data (default to None if empty)
        key_features = request.form.get("key_features") or None
        simplicity = request.form.get("simplicity") or None
        interchange_faster = request.form.get("interchange_faster") or None
        description1 = request.form.get("description1") or None
        excellent_streamlining = request.form.get("excellent_streamlining") or None
        description2 = request.form.get("description2") or None
        communicate_better = request.form.get("communicate_better") or None
        description3 = request.form.get("description3") or None

        # Handle file upload
        image = request.files.get("image")
        image_path = None
        if image and image.filename:
            filename = secure_filename(image.filename)  # Secure filename
            image_path = os.path.join(UPLOAD_FOLDER, filename)
            image.save(image_path)
            image_path = f"/{image_path}"  # Convert to web-accessible path

        # Response data
        response_data = {
            "key_features": key_features,
            "simplicity": simplicity,
            "interchange_faster": interchange_faster,
            "description1": description1,
            "excellent_streamlining": excellent_streamlining,
            "description2": description2,
            "communicate_better": communicate_better,
            "description3": description3,
            "image_path": image_path,
        }

        return jsonify({"message": "Content updated successfully!", "data": response_data}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@admin_homeed.route('/homesec3_update_content', methods=["POST"])
def homesec3_update_content():
    try:
        # Get form data (default to None if empty)
        shift_swaps = request.form.get("shift_swaps") or None
        description = request.form.get("description") or None

        # Handle file upload
        image = request.files.get("image")
        image_path = None
        if image and image.filename:
            filename = secure_filename(image.filename)  # Secure filename
            image_path = os.path.join(UPLOAD_FOLDER, filename)
            image.save(image_path)
            image_path = f"/{image_path}"  # Convert to web-accessible path

        # Response data
        response_data = {
            "shift_swaps": shift_swaps,
            "description": description,
            "image_path": image_path,
        }

        return jsonify({"message": "Content updated successfully!", "data": response_data}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500