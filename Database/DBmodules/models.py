from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
# Define the base class
Base = declarative_base()

# Define the User table
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    phone_number = Column(String(20))
    street_address = Column(String(100))
    city = Column(String(50))
    state = Column(String(50))
    zip_code = Column(String(20))
    company = Column(String(100))
    shift = Column(String(50))
    password = Column(String(50))

class indUser(Base):
    __tablename__ = "indusers"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    phone_number = Column(String(20))
    street_address = Column(String(100))
    city = Column(String(50))
    state = Column(String(50))
    zip_code = Column(String(20))
    password = Column(String(50))

class Inusersub(Base):
    __tablename__ = "indusersub"

    id  = Column(Integer , primary_key=True , autoincrement=True)
    user_id = Column(Integer , nullable=False)
    SubType = Column(String(50) , nullable=False)
    TnOfShifts = Column(Integer , nullable=False)





class shedule(Base):
    __tablename__ = "Sheduling"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)  # Foreign key to the User table
    shed_startdate = Column(String(50), nullable=False)
    shed_enddate = Column(String(50), nullable=False)
    shed_duration = Column(String(50) , nullable=False)
    shed_location = Column(String(50), nullable=False)
    shed_hourly_rate = Column(String(50), nullable=False)
    shed_status = Column(String(50), nullable=False)
    shed_description = Column(String(5000), nullable=False)
    
    # Optionally, you can also define a relationship here to access the associated User
    user = relationship("User", backref="schedules")

class recivedShift(Base):
    __tablename__ = "recived_shift"

    id = Column(Integer , primary_key=True ,  autoincrement=True)
    shed_id  = Column(Integer, nullable=False)
    shed_userid = Column(Integer , nullable=False)
    reciver_user_id = Column(Integer , nullable=False)
    sender_id = Column(Integer , nullable=False)


class sentShifts(Base):
    __tablename__ = "sent_Shifts"

    id  = Column(Integer , primary_key=True , autoincrement=True)
    shed_id = Column(Integer , nullable=False)
    shed_userid = Column(Integer , nullable=False)
    sender_id = Column(Integer , nullable=False)


class Subscriptions(Base):
    __tablename__ = "subscriptions"

    id  = Column(Integer , primary_key=True , autoincrement=True)
    user_id = Column(Integer , nullable=False)
    SubType = Column(String(50) , nullable=False)
    TnOfShifts = Column(Integer , nullable=False)


# New tables
class Home(Base):
    __tablename__ = "home"
    id = Column(Integer, primary_key=True, autoincrement=True)
    hs1h1 = Column(String(1000), nullable=False)
    hs1desc1 = Column(String(1000), nullable=False)
    hs1h_t1 = Column(String(1000), nullable=False)
    hs1h_t2 = Column(String(1000), nullable=False)
    background_imgpath = Column(String(1000), nullable=False)

class HomeSection2(Base):
    __tablename__ = "home_section2"
    id = Column(Integer, primary_key=True, autoincrement=True)
    homesec2h1 = Column(String(1000), nullable=False)
    homesec2d1 = Column(String(1000), nullable=False)
    homesec2h21 = Column(String(1000), nullable=False)
    homesec2d2 = Column(String(1000), nullable=False)
    homesec2h22 = Column(String(1000), nullable=False)
    homesec2d3 = Column(String(1000), nullable=False)
    homesec2h23 = Column(String(1000), nullable=False)
    homesec2d4 = Column(String(1000), nullable=False)
    homesec2imgpath1 = Column(String(1000), nullable=False)

class HomeSection3(Base):
    __tablename__ = "home_section3"
    id = Column(Integer, primary_key=True, autoincrement=True)
    homesec3h1 = Column(String(1000), nullable=False)
    homesec3d1 = Column(String(1000), nullable=False)
    homesec3imgpath1 = Column(String(1000), nullable=False)

class AboutSection1(Base):
    __tablename__ = "about_section1"
    id = Column(Integer, primary_key=True, autoincrement=True)
    aboutsec1h1 = Column(String(1000), nullable=False)
    aboutsec1h2 = Column(String(1000), nullable=False)
    aboutsec1d1 = Column(String(1000), nullable=False)
    aboutsec1imgpath = Column(String(1000), nullable=False)

class AboutSection2(Base):
    __tablename__ = "about_section2"
    id = Column(Integer, primary_key=True, autoincrement=True)
    aboutsec2h1 = Column(String(1000), nullable=False)
    aboutsec2d1 = Column(String(1000), nullable=False)
    aboutsec2imgpath = Column(String(1000), nullable=False)

class SubscriptionSection1(Base):
    __tablename__ = "subscription_section1"
    id = Column(Integer, primary_key=True, autoincrement=True)
    subsec1f1 = Column(String(1000), nullable=False)
    subsec1h1 = Column(String(1000), nullable=False)
    subsec1pr = Column(String(1000), nullable=False)
    subsec1h2 = Column(String(1000), nullable=False)
    subsec1d1 = Column(String(1000), nullable=False)
    subsec1d2 = Column(String(1000), nullable=False)
    subsec1d3 = Column(String(1000), nullable=False)
    subsec1d4 = Column(String(1000), nullable=False)

class ContactUsSection1(Base):
    __tablename__ = "contact_us_section1"
    id = Column(Integer, primary_key=True, autoincrement=True)
    contactusec1h1 = Column(String(1000), nullable=False)
    contactusec1h2 = Column(String(1000), nullable=False)
    contactusec1d = Column(String(1000), nullable=False)
    contactusec1imgpath = Column(String(1000), nullable=False)

class SubPlandetails(Base):
    __tablename__ = "sub_plan_details"

    id = Column(Integer, primary_key=True, autoincrement=True)
    plan_id = Column(String(200), nullable=False)



# Database setup
DATABASE_URL = "sqlite:///user_accounts.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

# Create the tables in the database
# Base.metadata.create_all(engine)

# print("Database and User table created successfully.")
