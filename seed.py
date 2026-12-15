from faker import Faker

from app import app
from config import db
from models import Note, User

fake = Faker()


def seed_database():
    with app.app_context():
        Note.query.delete(synchronize_session=False)
        User.query.delete(synchronize_session=False)

        users = []
        for _ in range(10):
            username = fake.unique.user_name()
            email_domain = fake.email().split("@", 1)[1]
            user = User(
                username=username,
                email=f"{username}@{email_domain}",
            )
            user.password_hash = fake.password(
                length=14,
                special_chars=False,
            )
            user.notes = [
                Note(
                    title=fake.sentence(nb_words=6)[:50].strip(),
                    content=fake.text(max_nb_chars=500),
                )
                for _ in range(10)
            ]
            users.append(user)

        db.session.add_all(users)
        db.session.commit()


if __name__ == "__main__":
    seed_database()
