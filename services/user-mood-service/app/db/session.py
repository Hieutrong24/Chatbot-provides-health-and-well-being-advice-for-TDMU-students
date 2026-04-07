from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import settings

if settings.database_url in {'sqlite://', 'sqlite:///:memory:'}:
    engine = create_engine(
        settings.database_url,
        future=True,
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
        pool_pre_ping=True,
    )
elif settings.database_url.startswith('sqlite'):
    engine = create_engine(settings.database_url, future=True, connect_args={'check_same_thread': False}, pool_pre_ping=True)
else:
    engine = create_engine(settings.database_url, future=True, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
