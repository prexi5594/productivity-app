from flask import Blueprint, request
from extensions import db
from models.note import Note
from flask_jwt_extended import jwt_required, get_jwt_identity

notes_bp = Blueprint("notes", __name__)

@notes_bp.route("/notes", methods=["GET"])
@jwt_required()
def get_notes():
    user_id = get_jwt_identity()

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    notes = Note.query.filter_by(user_id=user_id).paginate(page=page, per_page=per_page)

    return {
        "data": [
            {"id": n.id, "title": n.title, "content": n.content}
            for n in notes.items
        ],
        "page": page,
        "total_pages": notes.pages
    }


@notes_bp.route("/notes", methods=["POST"])
@jwt_required()
def create_note():
    user_id = get_jwt_identity()
    data = request.get_json()

    note = Note(
        title=data.get("title"),
        content=data.get("content"),
        user_id=user_id
    )

    db.session.add(note)
    db.session.commit()

    return {"message": "Created"}, 201


@notes_bp.route("/notes/<int:id>", methods=["GET"])
@jwt_required()
def get_note(id):
    user_id = get_jwt_identity()

    note = Note.query.filter_by(id=id, user_id=user_id).first()

    if not note:
        return {"error": "Not found"}, 404

    return {"id": note.id, "title": note.title, "content": note.content}


@notes_bp.route("/notes/<int:id>", methods=["PATCH"])
@jwt_required()
def update_note(id):
    user_id = get_jwt_identity()

    note = Note.query.filter_by(id=id, user_id=user_id).first()

    if not note:
        return {"error": "Not found"}, 404

    data = request.get_json()

    note.title = data.get("title", note.title)
    note.content = data.get("content", note.content)

    db.session.commit()

    return {"message": "Updated"}


@notes_bp.route("/notes/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_note(id):
    user_id = get_jwt_identity()

    note = Note.query.filter_by(id=id, user_id=user_id).first()

    if not note:
        return {"error": "Not found"}, 404

    db.session.delete(note)
    db.session.commit()

    return {"message": "Deleted"}