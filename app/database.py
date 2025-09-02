from time import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import psycopg2
from psycopg2.extras import RealDictCursor

try:
    from config import settings
except ModuleNotFoundError:
    from ..config import settings

# Database connection settings
# SQLALCHEMY_DATABASE_URL = "postgresql://<username>:<password>@<host>/<database>"
SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}"

# Create the SQLAlchemy engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Create a configured "Session" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create a base class for declarative models
Base = declarative_base()

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# for docementation purposes only
# while True:

#     # Database connection setup
#     # Ensure you have the psycopg2 package installed
#     try:
#         conn = psycopg2.connect(
#             host="localhost",
#             database="FastAPI",
#             user="postgres",
#             password="Ahmad213#",
#             cursor_factory=RealDictCursor)
#         cursor = conn.cursor()
#         print("Database connection successful")
#         break  # Exit the loop if connection is successful


#     except Exception as e:
#         print("Database connection failed")
#         print(f"Error: {e}")
#         time.sleep(3)