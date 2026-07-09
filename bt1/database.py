from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATA_URL = "mysql+pymysql://root:061107@localhost/kids"

engine = create_engine(DATA_URL)

Base = declarative_base()

LocalSession = sessionmaker(
    autoflush=False,
    autocommit = False,
    bind=engine
)

def get_db():
    db = LocalSession()
    try: 
        yield db
    finally:
        db.close()
