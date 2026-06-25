from Services.Database import engine
from Services.Database import Base

from Models.User import User
from Models.ChatHistory import ChatHistory
from Models.Document import Document

Base.metadata.create_all(
    bind=engine
)

print("Tables Created Successfully")

