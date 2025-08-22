"""Tests for API Client"""
from typing import AsyncGenerator

import pytest
import pytest_asyncio

from api_client import JSONPlaceholderClient
from schema import APIResponse


@pytest_asyncio.fixture
async def client() -> AsyncGenerator[JSONPlaceholderClient, None]:
    """Provide a JSONPlaceholderClient instance and close it after test."""
    cl = JSONPlaceholderClient()
    yield cl
    await cl.close()


@pytest.mark.asyncio
async def test_get_todo(client: JSONPlaceholderClient) -> None:
    """Test fetching a todo by ID"""
    response: APIResponse = await client.todo(1)

    assert response.success is True
    assert isinstance(response.payload, dict)
    assert response.payload["id"] == 1
    assert response.payload["title"] == "delectus aut autem"
    assert response.payload["completed"] is False

    await client.close()


@pytest.mark.asyncio
async def test_get_comments_for_post(client: JSONPlaceholderClient) -> None:
    """Test fetching comments for post"""
    response: APIResponse = await client.comments(1)

    assert response.success is True
    assert isinstance(response.payload, list)
    assert response.payload[0]["postId"] == 1
    assert "email" in response.payload[0]

    await client.close()


@pytest.mark.asyncio
async def test_get_albums_for_user(client: JSONPlaceholderClient) -> None:
    """Test fetching albums for a user"""
    response: APIResponse = await client.albums(1)

    assert response.success is True
    assert isinstance(response.payload, list)
    assert response.payload[0]["userId"] == 1
    assert "title" in response.payload[0]

    await client.close()


@pytest.mark.asyncio
async def test_get_todo_not_found(client: JSONPlaceholderClient) -> None:
    """Should return 404 when todo does not exist."""
    invalid_todo_id = 99999
    http_not_found = 404
    response: APIResponse = await client.todo(invalid_todo_id)

    assert not response.success
    assert response.status_code == http_not_found
    assert response.payload is None
    assert response.error is not None

    await client.close()
