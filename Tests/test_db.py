

# This is the file to test postgresql is working or not



from Services.Database import SessionLocal
from Models.User import User

db = SessionLocal()

users = db.query(User).all()

for user in users:
    print(
        user.id,
        user.username
    )

db.close()