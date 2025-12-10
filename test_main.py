import pytest
from fastapi.testclient import TestClient
from main import app
from datetime import datetime

client = TestClient(app)


def test_summaries_endpoint_returns_10_words():
    """Test that the endpoint returns exactly 10 words when input has more than 10"""
    text = "This is a test sentence with more than ten words to verify the summary functionality works correctly"
    response = client.post("/summaries", json={"text": text})
    
    assert response.status_code == 200
    data = response.json()
    
    assert "summary" in data
    summary_words = data["summary"].split()
    assert len(summary_words) == 10
    
    expected_words = text.split()[:10]
    assert summary_words == expected_words


def test_summaries_endpoint_returns_timestamp():
    """Test that the endpoint returns a timestamp field"""
    text = "This is a test"
    response = client.post("/summaries", json={"text": text})
    
    assert response.status_code == 200
    data = response.json()
    
    assert "timestamp" in data
    
    timestamp = data["timestamp"]
    assert isinstance(timestamp, str)
    
    try:
        datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    except ValueError:
        pytest.fail("Timestamp is not in valid ISO format")


def test_summaries_endpoint_with_less_than_10_words():
    """Test that the endpoint handles text with fewer than 10 words"""
    text = "Short text"
    response = client.post("/summaries", json={"text": text})
    
    assert response.status_code == 200
    data = response.json()
    
    assert "summary" in data
    assert "timestamp" in data
    
    summary_words = data["summary"].split()
    assert len(summary_words) == 2
    assert data["summary"] == "Short text"


def test_summaries_endpoint_with_exactly_10_words():
    """Test that the endpoint handles text with exactly 10 words"""
    text = "one two three four five six seven eight nine ten"
    response = client.post("/summaries", json={"text": text})
    
    assert response.status_code == 200
    data = response.json()
    
    summary_words = data["summary"].split()
    assert len(summary_words) == 10

