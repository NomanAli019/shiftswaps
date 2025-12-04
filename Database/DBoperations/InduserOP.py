from sqlalchemy.orm import sessionmaker
from Database.DBmodules.models import Session , indUser

class IndUserOP:
    def __init__(self):
        self.session = Session()

    def insert_user(self, first_name, last_name, email, phone_number=None, street_address=None, 
                    city=None, state=None, zip_code=None,  password=None):
        """Insert a new user into the database."""
        existing_user = self.session.query(indUser).filter(indUser.email == email).first()
        if existing_user:
            print("Error: Email already exists.")
            return 0
        new_user = indUser(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            street_address=street_address,
            city=city,
            state=state,
            zip_code=zip_code,
            password=password

        )
        try:
            self.session.add(new_user)
            self.session.commit()
            print("User added successfully.")
        except Exception as e:
            self.session.rollback()
            print("Error inserting user:", e)
        finally:
            self.session.close()
            return 1

    def update_password(self, email, new_password):
        """Update the password of an existing user based on the email."""
        try:
            existing_user = self.session.query(indUser).filter(indUser.email == email).first()
            if existing_user:
                existing_user.password = new_password
                self.session.commit()
                print("Password updated successfully.")
                return 1
            else:
                print("Error: Email not found.")
                return 0
        except Exception as e:
            self.session.rollback()
            print("Error updating password:", e)
            return 0
        finally:
            self.session.close()

    def ch_user(self , email):
        existing_user = self.session.query(indUser).filter(indUser.email == email).first()
        if existing_user:
            return 0
        else:
            return 1
        
    def get_user(self , userid):
        existing_user = self.session.query(indUser).filter(indUser.id == userid).first()
        if existing_user:
            return existing_user
        else:
            return None
        
    def check_user(self , email , password):
        try:
            user = self.session.query(indUser).filter(indUser.email == email, indUser.password == password).first()
            if user:
                user_data = { "id": user.id, "first_name": user.first_name, 
                             "last_name": user.last_name, "email": user.email,
                            "phone_number": user.phone_number, "street_address": user.street_address,
                            "city": user.city, "state": user.state, "zip_code": user.zip_code }
                return user_data
            else:
                return None
        except Exception as e: 
            print("Error fetching user:", e) 
            return None 
        finally: self.session.close()

    def update_state(self,email,statenew):
        try:
            existing_user = self.session.query(indUser).filter(indUser.email == email).first()
            if existing_user:
                existing_user.state = statenew
                self.session.commit()
                print("state updated successfully.")
                return 1
        except Exception as e:
            self.session.rollback()
            print("Error updating password:", e)
            return 0
        finally:
            self.session.close()

    def update_zip(self,email,newzip):
        try:
            existing_user = self.session.query(indUser).filter(indUser.email == email).first()
            if existing_user:
                existing_user.zip_code = newzip
                self.session.commit()
                print("zip updated successfully.")
                return 1
        except Exception as e:
            self.session.rollback()
            print("Error updating password:", e)
            return 0
        finally:
            self.session.close()