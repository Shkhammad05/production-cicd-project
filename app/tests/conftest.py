import pytest
from starlette.testclient import TestClient
from app.database import Base, engine  # Adjust import paths to match your project
from app.main import app

@pytest.fixture(scope="module", autouse=True)
def setup_database():
    # 1. Create all tables in the test database before running tests
    Base.metadata.create_all(bind=engine)
    
    yield
    
    # 2. Clean up/Drop tables after tests are finished (Optional but recommended)
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def client():
    # If your FastAPI app overrides dependencies, make sure it's hooked up here
    with TestClient(app) as c:
        yield c