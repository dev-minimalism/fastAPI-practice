from urllib.parse import quote_plus

from sqlalchemy import create_engine

from api.models.task import Base

username = "pinkspider"
password = quote_plus("levelup!@#")
host = "dev.pink-spider.io"
port = 3306
database = "db"

DB_URL = f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}?charset=utf8"

db_engine = create_engine(DB_URL, echo=True)


def reset_database():
  Base.metadata.drop_all(bind=db_engine)
  Base.metadata.create_all(bind=db_engine)


if __name__ == "__main__":
  reset_database()
