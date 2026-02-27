

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cd0ad40b48c34c1c929441b2e20bf0f5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIxNjczNzYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWM5ZDY4LTExMDEtNzMzMS1hMGRlLTVhN2RkYzdlMjMwNiJdfSwicnciOnsibnMiOlsiMDE5YzlkNjgtMTEwMS03MzMxLWEwZGUtNWE3ZGRjN2UyMzA2Il19fSwicmlkIjoiN2RiOGVlOGItMDk4MC00NTEzLWFmZDktYWZiM2FkNzk1ZTRjIn0.JMt81ddQ5gc85fKXKyDdwKYslUnhzzDJY4H3ErItwoeoOFBm7qL60b_gQWQcvQGZQtQuQNgG4z3aDCJiEa47CA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

