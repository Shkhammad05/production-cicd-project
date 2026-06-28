import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Define the connection string. In production, this would point to Azure SQL via environment variables.
# We default to a localized SQLite file for development.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./production_app.db")

# 2. Instantiate the core engine interface.
# 'connect_args={"check_same_thread": False}' is required ONLY for SQLite to allow concurrent async requests.
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)

# 3. Establish a session factory. 
# 'autocommit=False' ensures transactions are committed explicitly.
# 'autoflush=False' prevents session modifications from pushing changes before validation.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the declarative operational mapping base class. All database models will inherit from this.
Base = declarative_base()

# 5. Dependency Injection helper function to manage database session lifecycle.
def get_db():
    """
    Yields a thread-safe database session context.
    Guarantees that connection blocks are closed cleanly after the HTTP request terminates.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()