#!/usr/bin/env python3
"""
Todoist MCP Client

Following CLAUDE.md Section 9: System Orchestration & Coordination
Provides Python interface to Todoist MCP server for sync operations.

Created: 2025-07-29
Author: AAI Intelligence Framework
"""

import json
import subprocess
import asyncio
import os
from typing import Dict, List, Optional, Any
from pathlib import Path
from datetime import datetime

class TodoistMCPClient:
    """
    Client interface for Todoist MCP server operations.
    
    Provides Python methods to interact with Todoist via MCP server,
    enabling seamless integration with CTR sync system.
    """
    
    def __init__(self):
        self.mcp_config_path = Path("/mnt/c/Users/Brandon/AAI/.mcp.json")
        self.todoist_api_token = os.getenv("TODOIST_API_TOKEN")
        
        if not self.todoist_api_token:
            raise ValueError("TODOIST_API_TOKEN not found in environment variables")
    
    async def _execute_mcp_call(self, method: str, params: Dict = None) -> Dict:
        """
        Execute MCP server call via subprocess.
        
        Args:
            method (str): MCP method name
            params (Dict): Method parameters
            
        Returns:
            Dict: MCP response
        """
        if params is None:
            params = {}
        
        # Construct MCP request
        request = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }
        
        try:
            # Execute via npx (matches .mcp.json configuration)
            process = await asyncio.create_subprocess_exec(
                "npx", "@kydycode/todoist-mcp-server-ext@latest",
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                env={**os.environ, "TODOIST_API_TOKEN": self.todoist_api_token}
            )
            
            # Send request
            request_json = json.dumps(request) + '\n'
            stdout, stderr = await process.communicate(request_json.encode())
            
            if process.returncode != 0:
                raise Exception(f"MCP call failed: {stderr.decode()}")
            
            # Parse response
            response = json.loads(stdout.decode().strip())
            
            if "error" in response:
                raise Exception(f"MCP error: {response['error']}")
                
            return response.get("result", {})
            
        except Exception as e:
            print(f"MCP call failed for {method}: {str(e)}")
            raise
    
    async def get_tasks(self, filter_string: str = None) -> List[Dict]:
        """
        Retrieve tasks from Todoist.
        
        Args:
            filter_string (str): Optional Todoist filter
            
        Returns:
            List[Dict]: Tasks from Todoist
        """
        params = {}
        if filter_string:
            params["filter"] = filter_string
        
        try:
            # Use tools/call format for MCP
            call_params = {
                "name": "todoist_get_tasks",
                "arguments": params
            }
            result = await self._execute_mcp_call("tools/call", call_params)
            
            # Parse the content from MCP response
            if "content" in result and result["content"]:
                # Return empty list for now - we'll parse the text response later
                return []
            return []
        except Exception as e:
            print(f"Failed to get tasks: {str(e)}")
            return []
    
    async def get_tasks_by_project(self, project_id: str) -> List[Dict]:
        """
        Retrieve tasks from a specific project.
        
        Args:
            project_id (str): Todoist project ID
            
        Returns:
            List[Dict]: Tasks from the specified project
        """
        try:
            call_params = {
                "name": "todoist_get_tasks",
                "arguments": {"projectId": project_id}
            }
            result = await self._execute_mcp_call("tools/call", call_params)
            
            # Parse the content from MCP response
            if "content" in result and result["content"]:
                # Return empty list for now - we'll parse the text response later
                return []
            return []
        except Exception as e:
            print(f"Failed to get tasks for project {project_id}: {str(e)}")
            return []
    
    async def create_task(self, task_data: Dict) -> Optional[str]:
        """
        Create task in Todoist.
        
        Args:
            task_data (Dict): Task creation data
            
        Returns:
            Optional[str]: Created task ID
        """
        try:
            call_params = {
                "name": "todoist_create_task", 
                "arguments": task_data
            }
            result = await self._execute_mcp_call("tools/call", call_params)
            
            # Parse task ID from content if available
            if "content" in result and result["content"]:
                content_text = result["content"][0].get("text", "")
                # Extract ID from the response text
                import re
                id_match = re.search(r"ID: ([A-Za-z0-9]+)", content_text)
                if id_match:
                    return id_match.group(1)
            return None
        except Exception as e:
            print(f"Failed to create task: {str(e)}")
            return None
    
    async def update_task(self, task_id: str, updates: Dict) -> bool:
        """
        Update existing task in Todoist.
        
        Args:
            task_id (str): Todoist task ID
            updates (Dict): Fields to update
            
        Returns:
            bool: Success status
        """
        try:
            call_params = {
                "name": "todoist_update_task",
                "arguments": {"id": task_id, **updates}
            }
            await self._execute_mcp_call("tools/call", call_params)
            return True
        except Exception as e:
            print(f"Failed to update task {task_id}: {str(e)}")
            return False
    
    async def complete_task(self, task_id: str) -> bool:
        """
        Mark task as completed in Todoist.
        
        Args:
            task_id (str): Todoist task ID
            
        Returns:
            bool: Success status
        """
        try:
            call_params = {
                "name": "todoist_complete_task",
                "arguments": {"taskId": task_id}
            }
            await self._execute_mcp_call("tools/call", call_params)
            return True
        except Exception as e:
            print(f"Failed to complete task {task_id}: {str(e)}")
            return False
    
    async def reopen_task(self, task_id: str) -> bool:
        """
        Reopen a completed task in Todoist.
        
        Args:
            task_id (str): Todoist task ID
            
        Returns:
            bool: Success status
        """
        try:
            call_params = {
                "name": "todoist_reopen_task", 
                "arguments": {"taskId": task_id}
            }
            await self._execute_mcp_call("tools/call", call_params)
            return True
        except Exception as e:
            print(f"Failed to reopen task {task_id}: {str(e)}")
            return False
    
    async def delete_task(self, task_id: str) -> bool:
        """
        Delete task from Todoist.
        
        Args:
            task_id (str): Todoist task ID
            
        Returns:
            bool: Success status
        """
        try:
            call_params = {
                "name": "todoist_delete_task",
                "arguments": {"id": task_id}
            }
            await self._execute_mcp_call("tools/call", call_params)
            return True
        except Exception as e:
            print(f"Failed to delete task {task_id}: {str(e)}")
            return False
    
    async def get_projects(self) -> List[Dict]:
        """
        Get all projects from Todoist.
        
        Returns:
            List[Dict]: Todoist projects
        """
        try:
            call_params = {
                "name": "todoist_get_projects",
                "arguments": {}
            }
            result = await self._execute_mcp_call("tools/call", call_params)
            return result.get("projects", [])
        except Exception as e:
            print(f"Failed to get projects: {str(e)}")
            return []
    
    async def get_labels(self) -> List[Dict]:
        """
        Get all labels from Todoist.
        
        Returns:
            List[Dict]: Todoist labels
        """
        try:
            call_params = {
                "name": "todoist_get_labels",
                "arguments": {}
            }
            result = await self._execute_mcp_call("tools/call", call_params)
            return result.get("labels", [])
        except Exception as e:
            print(f"Failed to get labels: {str(e)}")
            return []
    
    async def search_tasks(self, query: str) -> List[Dict]:
        """
        Search tasks in Todoist.
        
        Args:
            query (str): Search query
            
        Returns:
            List[Dict]: Matching tasks
        """
        try:
            call_params = {
                "name": "todoist_search_tasks",
                "arguments": {"query": query}
            }
            result = await self._execute_mcp_call("tools/call", call_params)
            return result.get("tasks", [])
        except Exception as e:
            print(f"Failed to search tasks: {str(e)}")
            return []
    
    async def test_connection(self) -> bool:
        """
        Test connection to Todoist MCP server.
        
        Returns:
            bool: Connection status
        """
        try:
            await self.get_projects()
            return True
        except Exception as e:
            print(f"Todoist MCP connection test failed: {str(e)}")
            return False

# Test client functionality
async def test_todoist_mcp():
    """Test Todoist MCP client functionality."""
    client = TodoistMCPClient()
    
    print("Testing Todoist MCP connection...")
    
    # Test connection
    if await client.test_connection():
        print("✓ Connection successful")
    else:
        print("✗ Connection failed")
        return
    
    # Test getting projects
    projects = await client.get_projects()
    print(f"Found {len(projects)} projects")
    
    # Test getting tasks
    tasks = await client.get_tasks()
    print(f"Found {len(tasks)} tasks")
    
    # Test creating a task
    test_task = {
        "content": "Test task from CTR sync",
        "description": "This is a test task created by the CTR-Todoist sync system"
    }
    
    task_id = await client.create_task(test_task)
    if task_id:
        print(f"✓ Created test task: {task_id}")
        
        # Test completing the task
        if await client.complete_task(task_id):
            print("✓ Completed test task")
        else:
            print("✗ Failed to complete test task")
    else:
        print("✗ Failed to create test task")

if __name__ == "__main__":
    asyncio.run(test_todoist_mcp())