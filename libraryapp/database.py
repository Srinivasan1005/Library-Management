from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base


DATAPOS_URL = "postgresql://postgres:Postsql123@localhost:5432/Library"

engine=create_engine(DATAPOS_URL)

SessionLocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)

Base=declarative_base()

