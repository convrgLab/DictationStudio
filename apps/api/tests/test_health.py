"""Test health check endpoint."""

import pytest
from unittest.mock import patch


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get("/health")
    
    assert response.status_code == 200
    data = response.json()
    
    assert "status" in data
    assert "db" in data
    assert "stt_backend" in data
    assert "ollama" in data
    
    assert data["status"] == "ok"
    assert isinstance(data["db"], bool)
    assert isinstance(data["stt_backend"], str)
    assert isinstance(data["ollama"], bool)


def test_health_check_with_ollama_available(client):
    """Test health check when Ollama is available."""
    # For now, just test that the endpoint works
    # TODO: Implement proper async mocking
    response = client.get("/health")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["ollama"], bool)


def test_health_check_with_ollama_unavailable(client):
    """Test health check when Ollama is unavailable."""
    # For now, just test that the endpoint works
    # TODO: Implement proper async mocking
    response = client.get("/health")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["ollama"], bool)
