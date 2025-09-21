"""Test configuration and fixtures."""

import os
import tempfile
from typing import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from apps.api.main import app
from apps.api.db import get_db
from apps.api.models.base import Base
from apps.api.config import settings

# Import all models to ensure they are registered with SQLAlchemy
from apps.api.models import (
    workspace, project, folder, document, version, tag, 
    doc_tag, transcript, share, chat
)


# Create a temporary SQLite database for testing
@pytest.fixture(scope="session")
def test_db_url():
    """Create a temporary database URL for testing."""
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    os.close(db_fd)
    yield f"sqlite:///{db_path}"
    os.unlink(db_path)


@pytest.fixture(scope="session")
def test_engine(test_db_url):
    """Create a test database engine."""
    engine = create_engine(test_db_url, connect_args={"check_same_thread": False})
    
    # Enable foreign keys for SQLite
    from sqlalchemy import event
    @event.listens_for(engine, "connect")
    def set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
    
    return engine


@pytest.fixture(scope="session")
def test_session_factory(test_engine):
    """Create a test session factory."""
    return sessionmaker(bind=test_engine)


@pytest.fixture
def test_db(test_engine, test_session_factory):
    """Create a test database session."""
    # Create all tables
    Base.metadata.create_all(bind=test_engine)
    
    # Create session
    session = test_session_factory()
    
    yield session
    
    # Clean up
    session.close()
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client(test_db):
    """Create a test client with database override."""
    def override_get_db():
        yield test_db
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


@pytest.fixture
def api_key():
    """Test API key."""
    return "test-api-key"


@pytest.fixture
def client_with_auth(client, api_key):
    """Create a test client with API key authentication."""
    # Set API key in environment
    original_api_key = settings.api_key
    settings.api_key = api_key
    
    # Create a new client that includes the API key header
    class AuthenticatedTestClient:
        def __init__(self, client, api_key):
            self.client = client
            self.api_key = api_key
        
        def get(self, url, **kwargs):
            headers = kwargs.get('headers', {})
            headers['X-API-Key'] = self.api_key
            kwargs['headers'] = headers
            return self.client.get(url, **kwargs)
        
        def post(self, url, **kwargs):
            headers = kwargs.get('headers', {})
            headers['X-API-Key'] = self.api_key
            kwargs['headers'] = headers
            return self.client.post(url, **kwargs)
        
        def put(self, url, **kwargs):
            headers = kwargs.get('headers', {})
            headers['X-API-Key'] = self.api_key
            kwargs['headers'] = headers
            return self.client.put(url, **kwargs)
        
        def patch(self, url, **kwargs):
            headers = kwargs.get('headers', {})
            headers['X-API-Key'] = self.api_key
            kwargs['headers'] = headers
            return self.client.patch(url, **kwargs)
        
        def delete(self, url, **kwargs):
            headers = kwargs.get('headers', {})
            headers['X-API-Key'] = self.api_key
            kwargs['headers'] = headers
            return self.client.delete(url, **kwargs)
    
    yield AuthenticatedTestClient(client, api_key)
    
    # Restore original API key
    settings.api_key = original_api_key


@pytest.fixture
def sample_workspace_data():
    """Sample workspace data for testing."""
    return {
        "name": "Test Workspace"
    }


@pytest.fixture
def sample_project_data():
    """Sample project data for testing."""
    return {
        "workspace_id": "test-workspace-id",
        "name": "Test Project",
        "color": "#2563eb"
    }
