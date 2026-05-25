from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url='postgresql://preetsagar:Psagar%4030@localhost:5432/myapp'
engine = create_engine(db_url)
Session= sessionmaker(autoflush=False, autocommit=False, bind=engine)