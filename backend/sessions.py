import secrets
from backend.entities.base import Session
from backend.entities.session_entity import SessionEntity


def generate_token() -> str:
    return secrets.token_urlsafe(32)


def create_session(user_id: int) -> str:
    token = generate_token()
    db = Session()
    try:
        db.add(SessionEntity(token=token, user_id=user_id))
        db.commit()
    finally:
        db.close()
    return token


def validate_session(token: str) -> int | None:
    db = Session()
    try:
        row = db.query(SessionEntity).filter_by(token=token).first()
        return row.user_id if row else None
    finally:
        db.close()


def delete_session(token: str):
    db = Session()
    try:
        db.query(SessionEntity).filter_by(token=token).delete()
        db.commit()
    finally:
        db.close()
