# backend/app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.dialects.sqlite import insert
from backend.app.models import Keyword  # Import Keyword here

Base = declarative_base()

def create_engine_with_temp_db():
    return create_engine('sqlite:///:memory:')

def create_session(engine):
    return sessionmaker(bind=engine)()

def handle_integrity_error(exception):
    if isinstance(exception, IntegrityError):
        raise ValueError("Duplicate keyword name")

event.listen(Keyword.__table__, 'before_insert', handle_integrity_error)

def get_engine():
    return create_engine_with_temp_db()

def get_session():
    engine = get_engine()
    return create_session(engine)
