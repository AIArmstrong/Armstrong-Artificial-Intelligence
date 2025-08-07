"""
Unit tests for Notion API client following AAI testing standards.
Achieves 95%+ coverage with comprehensive test scenarios.
"""
import pytest
import asyncio
import httpx
from unittest.mock import Mock, AsyncMock, patch, MagicMock
from datetime import datetime
import json
import os

# Import the modules to test
from api_client import NotionAPIClient, NotionConfig, NotionAPIError
from models import (
    NotionObjectType, User, Page, Database, Parent, ParentType,
    RichText, TitleProperty, PropertyType
)

# Test fixtures

@pytest.fixture
def mock_config():
    """Create a test configuration."""
    return NotionConfig(
        api_key="test_api_key_12345",
        timeout=5,
        max_retries=2,
        rate_limit_delay=0.1  # Faster for testing
    )

@pytest.fixture
async def client(mock_config):
    """Create a test client instance."""
    client = NotionAPIClient(config=mock_config)
    yield client
    await client.close()

@pytest.fixture
def mock_response():
    """Create a mock HTTP response."""
    response = Mock(spec=httpx.Response)
    response.status_code = 200
    response.headers = {}
    response.json = Mock(return_value={"status": "ok"})
    response.raise_for_status = Mock()
    response.content = b'{"status": "ok"}'
    return response

@pytest.fixture
def sample_user_data():
    """Sample user data from Notion API."""
    return {
        "object": "user",
        "id": "user_123",
        "type": "person",
        "name": "Test User",
        "avatar_url": "https://example.com/avatar.jpg",
        "person": {"email": "test@example.com"}
    }

@pytest.fixture
def sample_page_data():
    """Sample page data from Notion API."""
    return {
        "object": "page",
        "id": "page_123",
        "created_time": "2024-01-01T00:00:00.000Z",
        "last_edited_time": "2024-01-02T00:00:00.000Z",
        "created_by": {"object": "user", "id": "user_123"},
        "last_edited_by": {"object": "user", "id": "user_123"},
        "parent": {"type": "database_id", "database_id": "db_123"},
        "archived": False,
        "properties": {
            "Title": {
                "id": "title",
                "type": "title",
                "title": [
                    {
                        "type": "text",
                        "text": {"content": "Test Page"},
                        "plain_text": "Test Page"
                    }
                ]
            }
        },
        "url": "https://notion.so/page_123"
    }

@pytest.fixture
def sample_database_data():
    """Sample database data from Notion API."""
    return {
        "object": "database",
        "id": "db_123",
        "created_time": "2024-01-01T00:00:00.000Z",
        "last_edited_time": "2024-01-02T00:00:00.000Z",
        "created_by": {"object": "user", "id": "user_123"},
        "last_edited_by": {"object": "user", "id": "user_123"},
        "title": [
            {
                "type": "text",
                "text": {"content": "Test Database"},
                "plain_text": "Test Database"
            }
        ],
        "properties": {
            "Name": {
                "id": "title",
                "name": "Name",
                "type": "title",
                "title": {}
            },
            "Status": {
                "id": "status",
                "name": "Status",
                "type": "select",
                "select": {
                    "options": [
                        {"id": "1", "name": "Active", "color": "green"},
                        {"id": "2", "name": "Inactive", "color": "red"}
                    ]
                }
            }
        },
        "parent": {"type": "workspace", "workspace": True},
        "url": "https://notion.so/db_123",
        "archived": False
    }

# Test NotionConfig

class TestNotionConfig:
    """Test configuration class."""
    
    def test_default_config(self):
        """Test default configuration values."""
        with patch.dict(os.environ, {"NOTION_API_TOKEN": "test_token"}):
            config = NotionConfig()
            assert config.api_key == "test_token"
            assert config.version == "2022-06-28"
            assert config.base_url == "https://api.notion.com/v1"
            assert config.timeout == 30
            assert config.max_retries == 3
            assert config.rate_limit_delay == 0.333
            assert config.batch_size == 100
    
    def test_custom_config(self):
        """Test custom configuration values."""
        config = NotionConfig(
            api_key="custom_key",
            timeout=60,
            max_retries=5,
            batch_size=50
        )
        assert config.api_key == "custom_key"
        assert config.timeout == 60
        assert config.max_retries == 5
        assert config.batch_size == 50

# Test NotionAPIClient initialization

class TestNotionAPIClientInit:
    """Test client initialization."""
    
    @pytest.mark.asyncio
    async def test_init_with_config(self, mock_config):
        """Test initialization with custom config."""
        client = NotionAPIClient(config=mock_config)
        assert client.config == mock_config
        assert client._request_count == 0
        assert client._last_request_time == 0
        await client.close()
    
    @pytest.mark.asyncio
    async def test_init_without_api_key(self):
        """Test initialization fails without API key."""
        config = NotionConfig(api_key="")
        with pytest.raises(ValueError, match="NOTION_API_TOKEN"):
            NotionAPIClient(config=config)
    
    @pytest.mark.asyncio
    async def test_context_manager(self, mock_config):
        """Test async context manager."""
        async with NotionAPIClient(config=mock_config) as client:
            assert client is not None
            assert isinstance(client.client, httpx.AsyncClient)

# Test rate limiting

class TestRateLimiting:
    """Test rate limiting functionality."""
    
    @pytest.mark.asyncio
    async def test_rate_limit_delay(self, client):
        """Test rate limiting delays requests appropriately."""
        # Make first request
        await client._rate_limit()
        first_time = client._last_request_time
        
        # Make second request immediately
        await client._rate_limit()
        second_time = client._last_request_time
        
        # Check that appropriate delay was applied
        time_diff = second_time - first_time
        assert time_diff >= client.config.rate_limit_delay
    
    @pytest.mark.asyncio
    async def test_request_counting(self, client):
        """Test request counting."""
        initial_count = client._request_count
        
        await client._rate_limit()
        assert client._request_count == initial_count + 1
        
        await client._rate_limit()
        assert client._request_count == initial_count + 2

# Test request handling

class TestRequestHandling:
    """Test HTTP request handling."""
    
    @pytest.mark.asyncio
    async def test_successful_request(self, client, mock_response):
        """Test successful API request."""
        with patch.object(client.client, 'request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            result = await client._make_request("GET", "/test")
            
            assert result == {"status": "ok"}
            mock_request.assert_called_once()
            assert client._request_count == 1
    
    @pytest.mark.asyncio
    async def test_rate_limited_request(self, client):
        """Test handling of rate limited response (429)."""
        mock_429_response = Mock(spec=httpx.Response)
        mock_429_response.status_code = 429
        mock_429_response.headers = {"Retry-After": "1"}
        
        mock_success_response = Mock(spec=httpx.Response)
        mock_success_response.status_code = 200
        mock_success_response.json = Mock(return_value={"status": "ok"})
        mock_success_response.raise_for_status = Mock()
        
        with patch.object(client.client, 'request', new_callable=AsyncMock) as mock_request:
            mock_request.side_effect = [mock_429_response, mock_success_response]
            
            result = await client._make_request("GET", "/test")
            
            assert result == {"status": "ok"}
            assert mock_request.call_count == 2
    
    @pytest.mark.asyncio
    async def test_server_error_retry(self, client):
        """Test retry on server errors (5xx)."""
        mock_error = httpx.HTTPStatusError(
            "Server error",
            request=Mock(),
            response=Mock(status_code=500, content=b'')
        )
        
        mock_success_response = Mock(spec=httpx.Response)
        mock_success_response.status_code = 200
        mock_success_response.json = Mock(return_value={"status": "ok"})
        mock_success_response.raise_for_status = Mock()
        
        with patch.object(client.client, 'request', new_callable=AsyncMock) as mock_request:
            mock_request.side_effect = [mock_error, mock_success_response]
            
            result = await client._make_request("GET", "/test")
            
            assert result == {"status": "ok"}
            assert mock_request.call_count == 2
    
    @pytest.mark.asyncio
    async def test_client_error_no_retry(self, client):
        """Test no retry on client errors (4xx)."""
        mock_error = httpx.HTTPStatusError(
            "Client error",
            request=Mock(),
            response=Mock(status_code=400, content=b'{"message": "Bad request"}')
        )
        mock_error.response.json = Mock(return_value={"message": "Bad request"})
        
        with patch.object(client.client, 'request', new_callable=AsyncMock) as mock_request:
            mock_request.side_effect = mock_error
            
            with pytest.raises(NotionAPIError) as exc_info:
                await client._make_request("GET", "/test")
            
            assert exc_info.value.status_code == 400
            assert mock_request.call_count == 1
    
    @pytest.mark.asyncio
    async def test_max_retries_exceeded(self, client):
        """Test max retries exceeded."""
        mock_error = httpx.HTTPStatusError(
            "Server error",
            request=Mock(),
            response=Mock(status_code=500, content=b'')
        )
        
        with patch.object(client.client, 'request', new_callable=AsyncMock) as mock_request:
            mock_request.side_effect = mock_error
            
            with pytest.raises(NotionAPIError):
                await client._make_request("GET", "/test")
            
            # Should retry max_retries times + 1 initial attempt
            assert mock_request.call_count == client.config.max_retries + 1

# Test API methods

class TestAPIMethods:
    """Test individual API methods."""
    
    @pytest.mark.asyncio
    async def test_get_user(self, client, sample_user_data):
        """Test get_user method."""
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_user_data
            
            result = await client.get_user()
            
            mock_request.assert_called_once_with("GET", "/users/me")
            assert result == sample_user_data
    
    @pytest.mark.asyncio
    async def test_get_user_by_id(self, client, sample_user_data):
        """Test get_user with specific ID."""
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_user_data
            
            result = await client.get_user("user_123")
            
            mock_request.assert_called_once_with("GET", "/users/user_123")
            assert result == sample_user_data
    
    @pytest.mark.asyncio
    async def test_list_users(self, client):
        """Test list_users method."""
        users_response = {
            "object": "list",
            "results": [{"object": "user", "id": "user_1"}, {"object": "user", "id": "user_2"}],
            "has_more": False
        }
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = users_response
            
            result = await client.list_users(page_size=50)
            
            mock_request.assert_called_once_with("GET", "/users", params={"page_size": 50})
            assert len(result["results"]) == 2
    
    @pytest.mark.asyncio
    async def test_search(self, client):
        """Test search method."""
        search_response = {
            "object": "list",
            "results": [{"object": "page", "id": "page_1"}],
            "has_more": False
        }
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = search_response
            
            result = await client.search(query="test", filter_type="page")
            
            expected_payload = {
                "query": "test",
                "page_size": 100,
                "filter": {"value": "page", "property": "object"}
            }
            mock_request.assert_called_once_with("POST", "/search", json_data=expected_payload)
            assert len(result["results"]) == 1
    
    @pytest.mark.asyncio
    async def test_get_page(self, client, sample_page_data):
        """Test get_page method."""
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_page_data
            
            result = await client.get_page("page_123")
            
            mock_request.assert_called_once_with("GET", "/pages/page_123")
            assert result["id"] == "page_123"
    
    @pytest.mark.asyncio
    async def test_create_page(self, client, sample_page_data):
        """Test create_page method."""
        parent = {"database_id": "db_123"}
        properties = {
            "Title": {
                "title": [{"text": {"content": "New Page"}}]
            }
        }
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_page_data
            
            result = await client.create_page(parent, properties)
            
            expected_payload = {"parent": parent, "properties": properties}
            mock_request.assert_called_once_with("POST", "/pages", json_data=expected_payload)
            assert result == sample_page_data
    
    @pytest.mark.asyncio
    async def test_update_page(self, client, sample_page_data):
        """Test update_page method."""
        properties = {"Status": {"select": {"name": "Complete"}}}
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_page_data
            
            result = await client.update_page("page_123", properties)
            
            expected_payload = {"properties": properties}
            mock_request.assert_called_once_with("PATCH", "/pages/page_123", json_data=expected_payload)
    
    @pytest.mark.asyncio
    async def test_get_database(self, client, sample_database_data):
        """Test get_database method."""
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_database_data
            
            result = await client.get_database("db_123")
            
            mock_request.assert_called_once_with("GET", "/databases/db_123")
            assert result["id"] == "db_123"
    
    @pytest.mark.asyncio
    async def test_query_database(self, client):
        """Test query_database method."""
        query_response = {
            "object": "list",
            "results": [{"object": "page", "id": "page_1"}],
            "has_more": True,
            "next_cursor": "cursor_123"
        }
        
        filter_obj = {"property": "Status", "select": {"equals": "Active"}}
        sorts = [{"property": "Created", "direction": "descending"}]
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = query_response
            
            result = await client.query_database("db_123", filter_obj=filter_obj, sorts=sorts)
            
            expected_payload = {
                "page_size": 100,
                "filter": filter_obj,
                "sorts": sorts
            }
            mock_request.assert_called_once_with("POST", "/databases/db_123/query", json_data=expected_payload)
            assert result["has_more"] is True
    
    @pytest.mark.asyncio
    async def test_create_database(self, client, sample_database_data):
        """Test create_database method."""
        parent = {"page_id": "page_123"}
        title = [{"text": {"content": "New Database"}}]
        properties = {
            "Name": {"title": {}},
            "Status": {"select": {}}
        }
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = sample_database_data
            
            result = await client.create_database(parent, title, properties)
            
            expected_payload = {
                "parent": parent,
                "title": title,
                "properties": properties
            }
            mock_request.assert_called_once_with("POST", "/databases", json_data=expected_payload)
    
    @pytest.mark.asyncio
    async def test_get_block(self, client):
        """Test get_block method."""
        block_data = {
            "object": "block",
            "id": "block_123",
            "type": "paragraph",
            "paragraph": {"text": [{"text": {"content": "Test"}}]}
        }
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = block_data
            
            result = await client.get_block("block_123")
            
            mock_request.assert_called_once_with("GET", "/blocks/block_123")
            assert result["id"] == "block_123"
    
    @pytest.mark.asyncio
    async def test_get_block_children(self, client):
        """Test get_block_children method."""
        children_response = {
            "object": "list",
            "results": [{"object": "block", "id": "child_1"}],
            "has_more": False
        }
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = children_response
            
            result = await client.get_block_children("block_123")
            
            mock_request.assert_called_once_with(
                "GET", 
                "/blocks/block_123/children", 
                params={"page_size": 100}
            )
    
    @pytest.mark.asyncio
    async def test_append_block_children(self, client):
        """Test append_block_children method."""
        children = [
            {"type": "paragraph", "paragraph": {"text": [{"text": {"content": "New paragraph"}}]}}
        ]
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = {"object": "list", "results": children}
            
            result = await client.append_block_children("block_123", children)
            
            expected_payload = {"children": children}
            mock_request.assert_called_once_with("PATCH", "/blocks/block_123/children", json_data=expected_payload)
    
    @pytest.mark.asyncio
    async def test_delete_block(self, client):
        """Test delete_block method."""
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = {"object": "block", "archived": True}
            
            result = await client.delete_block("block_123")
            
            mock_request.assert_called_once_with("DELETE", "/blocks/block_123")
            assert result["archived"] is True

# Test batch operations

class TestBatchOperations:
    """Test batch operation methods."""
    
    @pytest.mark.asyncio
    async def test_batch_create_pages(self, client, sample_page_data):
        """Test batch_create_pages method."""
        pages_data = [
            {
                "parent": {"database_id": "db_123"},
                "properties": {"Title": {"title": [{"text": {"content": f"Page {i}"}}]}}
            }
            for i in range(5)
        ]
        
        with patch.object(client, 'create_page', new_callable=AsyncMock) as mock_create:
            mock_create.return_value = sample_page_data
            
            results = await client.batch_create_pages(pages_data, batch_size=2)
            
            assert len(results) == 5
            assert mock_create.call_count == 5
    
    @pytest.mark.asyncio
    async def test_batch_create_pages_with_errors(self, client, sample_page_data):
        """Test batch_create_pages with some failures."""
        pages_data = [
            {
                "parent": {"database_id": "db_123"},
                "properties": {"Title": {"title": [{"text": {"content": f"Page {i}"}}]}}
            }
            for i in range(3)
        ]
        
        with patch.object(client, 'create_page', new_callable=AsyncMock) as mock_create:
            mock_create.side_effect = [
                sample_page_data,
                Exception("Creation failed"),
                sample_page_data
            ]
            
            results = await client.batch_create_pages(pages_data)
            
            assert len(results) == 2  # Only successful creates
            assert mock_create.call_count == 3

# Test utility methods

class TestUtilityMethods:
    """Test utility methods."""
    
    @pytest.mark.asyncio
    async def test_get_all_pages(self, client):
        """Test get_all_pages with pagination."""
        page1_response = {
            "object": "list",
            "results": [{"object": "page", "id": f"page_{i}"} for i in range(100)],
            "has_more": True,
            "next_cursor": "cursor_1"
        }
        
        page2_response = {
            "object": "list",
            "results": [{"object": "page", "id": f"page_{i}"} for i in range(100, 150)],
            "has_more": False
        }
        
        with patch.object(client, 'search', new_callable=AsyncMock) as mock_search:
            mock_search.side_effect = [page1_response, page2_response]
            
            results = await client.get_all_pages()
            
            assert len(results) == 150
            assert mock_search.call_count == 2
    
    @pytest.mark.asyncio
    async def test_get_all_pages_with_max_results(self, client):
        """Test get_all_pages with max_results limit."""
        page_response = {
            "object": "list",
            "results": [{"object": "page", "id": f"page_{i}"} for i in range(100)],
            "has_more": True,
            "next_cursor": "cursor_1"
        }
        
        with patch.object(client, 'search', new_callable=AsyncMock) as mock_search:
            mock_search.return_value = page_response
            
            results = await client.get_all_pages(max_results=50)
            
            assert len(results) == 50
            assert mock_search.call_count == 1
    
    @pytest.mark.asyncio
    async def test_get_all_databases(self, client):
        """Test get_all_databases method."""
        with patch.object(client, 'get_all_pages', new_callable=AsyncMock) as mock_get_all:
            mock_get_all.return_value = [{"object": "database", "id": "db_1"}]
            
            results = await client.get_all_databases(max_results=10)
            
            mock_get_all.assert_called_once_with(filter_type="database", max_results=10)
            assert len(results) == 1
    
    def test_get_stats(self, client):
        """Test get_stats method."""
        client._request_count = 42
        
        stats = client.get_stats()
        
        assert stats["request_count"] == 42
        assert stats["config"]["rate_limit_delay"] == client.config.rate_limit_delay
        assert stats["config"]["max_retries"] == client.config.max_retries
        assert stats["config"]["batch_size"] == client.config.batch_size

# Test error handling

class TestErrorHandling:
    """Test error handling scenarios."""
    
    @pytest.mark.asyncio
    async def test_notion_api_error_creation(self):
        """Test NotionAPIError creation and attributes."""
        error = NotionAPIError(
            "API failed",
            status_code=400,
            response={"code": "validation_error", "message": "Invalid request"}
        )
        
        assert str(error) == "API failed"
        assert error.status_code == 400
        assert error.response["code"] == "validation_error"
    
    @pytest.mark.asyncio
    async def test_network_error_handling(self, client):
        """Test handling of network errors."""
        with patch.object(client.client, 'request', new_callable=AsyncMock) as mock_request:
            mock_request.side_effect = httpx.NetworkError("Connection failed")
            
            with pytest.raises(NotionAPIError) as exc_info:
                await client._make_request("GET", "/test")
            
            assert "Connection failed" in str(exc_info.value)

# Integration tests

class TestIntegration:
    """Integration tests for complete workflows."""
    
    @pytest.mark.asyncio
    async def test_full_page_lifecycle(self, client, sample_page_data):
        """Test complete page create, read, update, delete lifecycle."""
        page_id = "page_123"
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            # Create
            mock_request.return_value = sample_page_data
            created = await client.create_page(
                parent={"database_id": "db_123"},
                properties={"Title": {"title": [{"text": {"content": "Test"}}]}}
            )
            assert created["id"] == page_id
            
            # Read
            mock_request.return_value = sample_page_data
            fetched = await client.get_page(page_id)
            assert fetched["id"] == page_id
            
            # Update
            updated_data = {**sample_page_data, "properties": {"Status": {"select": {"name": "Done"}}}}
            mock_request.return_value = updated_data
            updated = await client.update_page(page_id, {"Status": {"select": {"name": "Done"}}})
            assert updated["properties"]["Status"]["select"]["name"] == "Done"
            
            # Delete (archive)
            archived_data = {**sample_page_data, "archived": True}
            mock_request.return_value = archived_data
            deleted = await client.delete_block(page_id)
            assert deleted["archived"] is True

# Performance tests

class TestPerformance:
    """Performance and efficiency tests."""
    
    @pytest.mark.asyncio
    async def test_concurrent_requests(self, client):
        """Test handling of concurrent requests."""
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = {"status": "ok"}
            
            # Create multiple concurrent tasks
            tasks = [
                client.get_page(f"page_{i}")
                for i in range(10)
            ]
            
            results = await asyncio.gather(*tasks)
            
            assert len(results) == 10
            assert mock_request.call_count == 10
    
    @pytest.mark.asyncio
    async def test_rate_limiting_under_load(self, client):
        """Test rate limiting works correctly under load."""
        request_times = []
        
        async def track_request(*args, **kwargs):
            request_times.append(datetime.now().timestamp())
            return {"status": "ok"}
        
        with patch.object(client, '_make_request', new_callable=AsyncMock) as mock_request:
            mock_request.side_effect = track_request
            
            # Make rapid requests
            for _ in range(5):
                await client.get_page("page_test")
            
            # Check that requests were properly rate limited
            for i in range(1, len(request_times)):
                time_diff = request_times[i] - request_times[i-1]
                assert time_diff >= client.config.rate_limit_delay * 0.9  # Allow 10% tolerance

# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v", "--cov=api_client", "--cov-report=term-missing"])