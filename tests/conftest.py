import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database.connection import Base, get_db


# Separate in-memory database for testing
TEST_DATABASE_URL = "sqlite:///:memory:"


engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={
        "check_same_thread": False
    },
    poolclass=StaticPool
)


TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


@pytest.fixture()
def client():

    # Create tables in the test database
    Base.metadata.create_all(bind=engine)

    # Create a test database session
    db = TestingSessionLocal()

    def override_get_db():
        try:
            yield db
        finally:
            pass

    # Tell FastAPI to use our test database
    app.dependency_overrides[get_db] = override_get_db

    # Create test client
    with TestClient(app) as test_client:
        yield test_client

    # Clean everything after the test
    db.close()
    Base.metadata.drop_all(bind=engine)

    # Remove dependency override
    app.dependency_overrides.clear()