from app import app
from extensions import db
from models.user import User
from models.note import Note

with app.app_context():
    print("Resetting database...")

    db.drop_all()
    db.create_all()

    # Create test user
    user = User(username="testuser")
    user.set_password("1234")

    db.session.add(user)
    db.session.commit()

    # Create notes
    for i in range(1, 6):
        note = Note(
            title=f"Note {i}",
            content=f"This is note number {i}",
            user_id=user.id
        )
        db.session.add(note)

    db.session.commit()

    print("Database seeded successfully!")