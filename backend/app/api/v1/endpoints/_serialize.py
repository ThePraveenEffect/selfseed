def to_dict(obj) -> dict:
    """Serialize a SQLAlchemy model instance to a plain dict (no response_model)."""
    return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}
