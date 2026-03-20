from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# This is the path to your SQLite database file.
# It will be auto-created when you first run the app.
DATABASE_URL = "sqlite:///./tasks.db"

# Create the engine — this is the actual connection to SQLite.
# check_same_thread=False is needed because FastAPI uses multiple threads.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal is a factory that creates new database sessions.
# Each request gets its own session, then closes it when done.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class all your models (tables) will inherit from.
Base = declarative_base()


# This function is a "dependency" — FastAPI will call it automatically
# for every route that needs database access.
# It opens a session, gives it to the route, then closes it after.
def get_db():
    db = SessionLocal()
    try:
        yield db       # give the session to the route handler
    finally:
        db.close()     # always close, even if an error happens