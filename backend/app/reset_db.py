# reset_db.py
from app.models import Base
from app.routes.prompt import engine

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

print("Database resettato.")
