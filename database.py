

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-66165a5633ac4d548de7d753c5f264a9-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ0NzU5OTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyNzAyLWQ5MDEtNzI4Yy1hYzIzLTRiYzA4ODIwNmQxMSJdfSwicnciOnsibnMiOlsiMDE5ZDI3MDItZDkwMS03MjhjLWFjMjMtNGJjMDg4MjA2ZDExIl19fSwicmlkIjoiZDc2YTIzOGItZGU4NC00M2ExLWE1MGQtNzEwZDRlZjk2OTQ0In0.n2XdqdP5sr3SGW5k0MQoqHS5QSkxUKB6mW5XoEFNHKBmf1NvLlThCcYvd-cGkXixjr_5uwiKWzy2Wqj-t74fAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

