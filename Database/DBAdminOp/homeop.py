from sqlalchemy.orm import sessionmaker
from Database.DBmodules.models import Session , Home

class AdminHomeOp:
    def __init__(self):
        self.session = Session()

    def insert_homedata(self, hs1h1, hs1desc1, hs1h_t1, hs1h_t2, background_imgpath ):
        
        new_content = Home(
        hs1h1=hs1h1,
        hs1desc1=hs1desc1,
        hs1h_t1=hs1h_t1,
        hs1h_t2=hs1h_t2,
        background_imgpath=background_imgpath)
        try:
            self.session.add(new_content)
            self.session.commit()
            print("content added successfully.")
        except Exception as e:
            self.session.rollback()
            print("Error inserting user:", e)
        finally:
            self.session.close()
            return 1
    
    def update_homedata(self, hs1h1=None, hs1desc1=None, hs1h_t1=None, hs1h_t2=None, background_imgpath=None):
        try:
            home_entry = self.session.query(Home).filter_by(id=1).first()
            
            if not home_entry:
                print("Error: No record found with the given ID.")
                return 0  # No update performed

            # Update only non-empty values
            if hs1h1 and hs1h1.strip():
                home_entry.hs1h1 = hs1h1
            if hs1desc1 and hs1desc1.strip():
                home_entry.hs1desc1 = hs1desc1
            if hs1h_t1 and hs1h_t1.strip():
                home_entry.hs1h_t1 = hs1h_t1
            if hs1h_t2 and hs1h_t2.strip():
                home_entry.hs1h_t2 = hs1h_t2
            if background_imgpath and background_imgpath.strip():
                home_entry.background_imgpath = background_imgpath

            self.session.commit()
            print("Content updated successfully.")
            return 1  # Success

        except Exception as e:
            self.session.rollback()
            print("Error updating data:", e)
            return 0  # Update failed

        finally:
            self.session.close()

    def check_homedata_exists(self, home_id):
        """Check if data exists for the given home_id"""
        try:
            home_entry = self.session.query(Home).filter_by(id=home_id).first()
            return bool(home_entry)  # Returns True if exists, False otherwise
        except Exception as e:
            print("Error checking data:", e)
            return False
        finally:
            self.session.close()