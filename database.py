from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# database_url = "mysql+pymysql://root:root@localhost:3306/mydb"
database_url = "postgresql+psycopg2://root:root@localhost:3306/mydb"

engine = create_engine(database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()