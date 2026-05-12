

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b42fc79baeb74d06a86728c179b72ddb-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg0NzcwNTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUxNTdlLTA3MDEtN2I5Ny04YzYxLTFlODg2ZWM3MDBhOSJdfSwicnciOnsibnMiOlsiMDE5ZTE1N2UtMDcwMS03Yjk3LThjNjEtMWU4ODZlYzcwMGE5Il19fSwicmlkIjoiMjNhZGU0ZTQtYWM3MS00MmY0LTg2YmEtN2JkZmIxZGI3YzZiIn0.CQ-yYG87OhcEAdu2tdLnxAiS1hzQEezApYO6_3Hq9HKlEgkdJ8AhMRLO63SoR-OiM8nSt1BtSx-3jn9QXbERBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

