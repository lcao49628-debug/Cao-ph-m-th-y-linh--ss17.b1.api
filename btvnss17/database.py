from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DATABASE_URL = "mysql+pymysql://root:123456@localhost/supply_chain"


engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(bind=engine)


Base = declarative_base()