"""
Database configuration and session management.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

_engine = None
_SessionLocal = None


def init_db(database_url: str = "sqlite:///lawyer_system.db", echo: bool = False):
    """
    Initialize the database engine and create all tables.

    Args:
        database_url: Database connection string. Defaults to a local SQLite file.
        echo: If True, SQLAlchemy will log all SQL statements.

    Returns:
        The SQLAlchemy engine instance.
    """
    global _engine, _SessionLocal

    _engine = create_engine(database_url, echo=echo)
    _SessionLocal = sessionmaker(bind=_engine)

    # Import models so they register with Base.metadata
    import lawyer_system.models  # noqa: F401

    Base.metadata.create_all(_engine)
    return _engine


def get_session():
    """
    Get a new database session.

    Returns:
        A new SQLAlchemy Session instance.

    Raises:
        RuntimeError: If init_db() has not been called yet.
    """
    if _SessionLocal is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    return _SessionLocal()
