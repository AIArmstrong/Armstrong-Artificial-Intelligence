"""
Notion API Client with Divine Intelligence Integration
Implements patterns from successful Todoist sync with AAI excellence standards
"""
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass
import httpx
from pydantic import BaseModel, Field, ConfigDict
import asyncio
from datetime import datetime
import os
from dotenv import load_dotenv
import logging
from enum import Enum

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class NotionConfig:
    """Configuration for Notion API client with divine patterns"""
    api_key: str = os.getenv("NOTION_API_TOKEN", "")
    version: str = "2022-06-28"
    base_url: str = "https://api.notion.com/v1"
    timeout: int = 30
    max_retries: int = 3
    rate_limit_delay: float = 0.333  # 3 requests per second per Notion limits
    batch_size: int = 100  # Maximum items per batch operation

class NotionAPIError(Exception):
    """Custom exception for Notion API errors"""
    def __init__(self, message: str, status_code: Optional[int] = None, response: Optional[Dict] = None):
        super().__init__(message)
        self.status_code = status_code
        self.response = response

class NotionAPIClient:
    """
    Enhanced Notion API client with divine intelligence patterns.
    
    Implements:
    - Automatic retry with exponential backoff
    - Rate limiting to respect API constraints
    - Batch operations for efficiency
    - Comprehensive error handling
    - Performance monitoring hooks
    
    Args:
        config: Optional NotionConfig instance
    """
    
    def __init__(self, config: Optional[NotionConfig] = None):
        """Initialize the Notion API client with configuration."""
        self.config = config or NotionConfig()
        
        if not self.config.api_key:
            raise ValueError("NOTION_API_TOKEN environment variable not set")
        
        self.client = httpx.AsyncClient(
            base_url=self.config.base_url,
            headers={
                "Authorization": f"Bearer {self.config.api_key}",
                "Notion-Version": self.config.version,
                "Content-Type": "application/json"
            },
            timeout=self.config.timeout
        )
        
        self._last_request_time = 0
        self._request_count = 0
        logger.info("Notion API client initialized with divine patterns")
    
    async def __aenter__(self):
        """Async context manager entry."""
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit with cleanup."""
        await self.close()
    
    async def close(self):
        """Close the HTTP client connection."""
        await self.client.aclose()
    
    async def _rate_limit(self):
        """
        Implement rate limiting to respect API constraints.
        Notion API allows 3 requests per second.
        """
        current_time = datetime.now().timestamp()
        elapsed = current_time - self._last_request_time
        
        if elapsed < self.config.rate_limit_delay:
            sleep_time = self.config.rate_limit_delay - elapsed
            logger.debug(f"Rate limiting: sleeping for {sleep_time:.3f}s")
            await asyncio.sleep(sleep_time)
        
        self._last_request_time = datetime.now().timestamp()
        self._request_count += 1
    
    async def _make_request(
        self,
        method: str,
        endpoint: str,
        json_data: Optional[Dict] = None,
        params: Optional[Dict] = None,
        retry_count: int = 0
    ) -> Dict[str, Any]:
        """
        Make an HTTP request with retry logic and error handling.
        
        Args:
            method: HTTP method (GET, POST, PATCH, DELETE)
            endpoint: API endpoint path
            json_data: Optional JSON payload
            params: Optional query parameters
            retry_count: Current retry attempt number
            
        Returns:
            Response JSON data
            
        Raises:
            NotionAPIError: On API errors after retries exhausted
        """
        await self._rate_limit()
        
        try:
            response = await self.client.request(
                method=method,
                url=endpoint,
                json=json_data,
                params=params
            )
            
            if response.status_code == 429:  # Rate limited
                if retry_count < self.config.max_retries:
                    retry_after = int(response.headers.get("Retry-After", 5))
                    logger.warning(f"Rate limited, retrying after {retry_after}s")
                    await asyncio.sleep(retry_after)
                    return await self._make_request(
                        method, endpoint, json_data, params, retry_count + 1
                    )
            
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            if retry_count < self.config.max_retries and e.response.status_code >= 500:
                # Retry on server errors with exponential backoff
                wait_time = 2 ** retry_count
                logger.warning(f"Server error, retrying in {wait_time}s")
                await asyncio.sleep(wait_time)
                return await self._make_request(
                    method, endpoint, json_data, params, retry_count + 1
                )
            
            error_data = e.response.json() if e.response.content else {}
            raise NotionAPIError(
                f"API request failed: {e}",
                status_code=e.response.status_code,
                response=error_data
            )
        
        except Exception as e:
            raise NotionAPIError(f"Request failed: {e}")
    
    # Core API Methods
    
    async def get_user(self, user_id: str = "me") -> Dict[str, Any]:
        """
        Retrieve user information.
        
        Args:
            user_id: User ID or "me" for authenticated user
            
        Returns:
            User object data
        """
        endpoint = f"/users/{user_id}" if user_id != "me" else "/users/me"
        return await self._make_request("GET", endpoint)
    
    async def list_users(self, start_cursor: Optional[str] = None, page_size: int = 100) -> Dict[str, Any]:
        """
        List all users in the workspace.
        
        Args:
            start_cursor: Pagination cursor
            page_size: Number of results per page (max 100)
            
        Returns:
            Paginated user list
        """
        params = {"page_size": min(page_size, 100)}
        if start_cursor:
            params["start_cursor"] = start_cursor
        
        return await self._make_request("GET", "/users", params=params)
    
    async def search(
        self,
        query: str = "",
        filter_type: Optional[str] = None,
        sort: Optional[Dict] = None,
        start_cursor: Optional[str] = None,
        page_size: int = 100
    ) -> Dict[str, Any]:
        """
        Search for pages and databases in workspace.
        
        Args:
            query: Search query string
            filter_type: Filter by object type ("page" or "database")
            sort: Sort configuration
            start_cursor: Pagination cursor
            page_size: Number of results per page
            
        Returns:
            Search results with pagination
        """
        payload = {
            "query": query,
            "page_size": min(page_size, self.config.batch_size)
        }
        
        if filter_type:
            payload["filter"] = {"value": filter_type, "property": "object"}
        if sort:
            payload["sort"] = sort
        if start_cursor:
            payload["start_cursor"] = start_cursor
        
        return await self._make_request("POST", "/search", json_data=payload)
    
    async def get_page(self, page_id: str) -> Dict[str, Any]:
        """
        Retrieve a page by ID.
        
        Args:
            page_id: The page ID
            
        Returns:
            Page object data
        """
        return await self._make_request("GET", f"/pages/{page_id}")
    
    async def create_page(self, parent: Dict, properties: Dict, children: Optional[List] = None) -> Dict[str, Any]:
        """
        Create a new page.
        
        Args:
            parent: Parent object (database or page)
            properties: Page properties
            children: Optional block children
            
        Returns:
            Created page object
        """
        payload = {
            "parent": parent,
            "properties": properties
        }
        
        if children:
            payload["children"] = children
        
        return await self._make_request("POST", "/pages", json_data=payload)
    
    async def update_page(self, page_id: str, properties: Dict) -> Dict[str, Any]:
        """
        Update page properties.
        
        Args:
            page_id: The page ID
            properties: Properties to update
            
        Returns:
            Updated page object
        """
        payload = {"properties": properties}
        return await self._make_request("PATCH", f"/pages/{page_id}", json_data=payload)
    
    async def get_database(self, database_id: str) -> Dict[str, Any]:
        """
        Retrieve database schema and metadata.
        
        Args:
            database_id: The database ID
            
        Returns:
            Database object with schema
        """
        return await self._make_request("GET", f"/databases/{database_id}")
    
    async def query_database(
        self,
        database_id: str,
        filter_obj: Optional[Dict] = None,
        sorts: Optional[List[Dict]] = None,
        start_cursor: Optional[str] = None,
        page_size: int = 100
    ) -> Dict[str, Any]:
        """
        Query a database with filters and sorting.
        
        Args:
            database_id: The database ID
            filter_obj: Filter conditions
            sorts: Sort configuration
            start_cursor: Pagination cursor
            page_size: Number of results per page
            
        Returns:
            Query results with pagination
        """
        payload = {"page_size": min(page_size, self.config.batch_size)}
        
        if filter_obj:
            payload["filter"] = filter_obj
        if sorts:
            payload["sorts"] = sorts
        if start_cursor:
            payload["start_cursor"] = start_cursor
        
        return await self._make_request("POST", f"/databases/{database_id}/query", json_data=payload)
    
    async def create_database(
        self,
        parent: Dict,
        title: List[Dict],
        properties: Dict,
        description: Optional[List[Dict]] = None
    ) -> Dict[str, Any]:
        """
        Create a new database.
        
        Args:
            parent: Parent page
            title: Database title
            properties: Database schema
            description: Optional description
            
        Returns:
            Created database object
        """
        payload = {
            "parent": parent,
            "title": title,
            "properties": properties
        }
        
        if description:
            payload["description"] = description
        
        return await self._make_request("POST", "/databases", json_data=payload)
    
    async def update_database(
        self,
        database_id: str,
        title: Optional[List[Dict]] = None,
        description: Optional[List[Dict]] = None,
        properties: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Update database schema and metadata.
        
        Args:
            database_id: The database ID
            title: Optional new title
            description: Optional new description
            properties: Optional schema updates
            
        Returns:
            Updated database object
        """
        payload = {}
        
        if title is not None:
            payload["title"] = title
        if description is not None:
            payload["description"] = description
        if properties is not None:
            payload["properties"] = properties
        
        return await self._make_request("PATCH", f"/databases/{database_id}", json_data=payload)
    
    async def get_block(self, block_id: str) -> Dict[str, Any]:
        """
        Retrieve a block by ID.
        
        Args:
            block_id: The block ID
            
        Returns:
            Block object data
        """
        return await self._make_request("GET", f"/blocks/{block_id}")
    
    async def get_block_children(
        self,
        block_id: str,
        start_cursor: Optional[str] = None,
        page_size: int = 100
    ) -> Dict[str, Any]:
        """
        Retrieve children of a block.
        
        Args:
            block_id: The parent block ID
            start_cursor: Pagination cursor
            page_size: Number of results per page
            
        Returns:
            Block children with pagination
        """
        params = {"page_size": min(page_size, self.config.batch_size)}
        if start_cursor:
            params["start_cursor"] = start_cursor
        
        return await self._make_request("GET", f"/blocks/{block_id}/children", params=params)
    
    async def append_block_children(self, block_id: str, children: List[Dict]) -> Dict[str, Any]:
        """
        Append children to a block.
        
        Args:
            block_id: The parent block ID
            children: List of child blocks to append
            
        Returns:
            Created blocks data
        """
        payload = {"children": children}
        return await self._make_request("PATCH", f"/blocks/{block_id}/children", json_data=payload)
    
    async def delete_block(self, block_id: str) -> Dict[str, Any]:
        """
        Delete a block (archive).
        
        Args:
            block_id: The block ID to delete
            
        Returns:
            Deleted block object
        """
        return await self._make_request("DELETE", f"/blocks/{block_id}")
    
    # Batch Operations
    
    async def batch_create_pages(self, pages_data: List[Dict], batch_size: Optional[int] = None) -> List[Dict]:
        """
        Create multiple pages in batches for efficiency.
        
        Args:
            pages_data: List of page configurations
            batch_size: Optional custom batch size
            
        Returns:
            List of created pages
        """
        batch_size = batch_size or self.config.batch_size
        results = []
        
        for i in range(0, len(pages_data), batch_size):
            batch = pages_data[i:i + batch_size]
            
            # Process batch concurrently
            tasks = [
                self.create_page(
                    parent=page["parent"],
                    properties=page["properties"],
                    children=page.get("children")
                )
                for page in batch
            ]
            
            batch_results = await asyncio.gather(*tasks, return_exceptions=True)
            
            for result in batch_results:
                if isinstance(result, Exception):
                    logger.error(f"Failed to create page: {result}")
                else:
                    results.append(result)
        
        return results
    
    # Utility Methods
    
    async def get_all_pages(self, filter_type: str = "page", max_results: Optional[int] = None) -> List[Dict]:
        """
        Retrieve all pages with automatic pagination.
        
        Args:
            filter_type: Object type filter
            max_results: Maximum number of results to retrieve
            
        Returns:
            List of all pages
        """
        all_results = []
        has_more = True
        start_cursor = None
        
        while has_more:
            response = await self.search(
                filter_type=filter_type,
                start_cursor=start_cursor,
                page_size=self.config.batch_size
            )
            
            all_results.extend(response.get("results", []))
            
            has_more = response.get("has_more", False)
            start_cursor = response.get("next_cursor")
            
            if max_results and len(all_results) >= max_results:
                return all_results[:max_results]
        
        return all_results
    
    async def get_all_databases(self, max_results: Optional[int] = None) -> List[Dict]:
        """
        Retrieve all databases with automatic pagination.
        
        Args:
            max_results: Maximum number of results
            
        Returns:
            List of all databases
        """
        return await self.get_all_pages(filter_type="database", max_results=max_results)
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get client statistics for monitoring.
        
        Returns:
            Dictionary with request count and other metrics
        """
        return {
            "request_count": self._request_count,
            "config": {
                "rate_limit_delay": self.config.rate_limit_delay,
                "max_retries": self.config.max_retries,
                "batch_size": self.config.batch_size
            }
        }


# Example usage for testing
async def test_client():
    """Test the Notion API client with basic operations."""
    async with NotionAPIClient() as client:
        try:
            # Get current user
            user = await client.get_user()
            logger.info(f"Authenticated as: {user.get('name', 'Unknown')}")
            
            # Search for pages
            pages = await client.search(filter_type="page", page_size=5)
            logger.info(f"Found {len(pages.get('results', []))} pages")
            
            # Get client stats
            stats = client.get_stats()
            logger.info(f"Client stats: {stats}")
            
        except NotionAPIError as e:
            logger.error(f"API error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")


if __name__ == "__main__":
    # Run test if executed directly
    asyncio.run(test_client())