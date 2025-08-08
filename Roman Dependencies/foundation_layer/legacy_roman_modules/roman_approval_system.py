"""
AAI Roman Approval System - User Approval Flow with UI Integration

This module implements a proper user approval system for Roman Command System
with timeout handling, UI integration, and comprehensive approval tracking.

Author: AAI Roman Command System Fix
Version: 1.0
Created: 2025-01-23
"""

import time
import json
import threading
from typing import Dict, Any, Optional, List, Callable
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
import logging


class ApprovalStatus(Enum):
    """Status of approval requests"""
    PENDING = "pending"
    APPROVED = "approved"
    DENIED = "denied"
    TIMEOUT = "timeout"
    ERROR = "error"


@dataclass
class ApprovalRequest:
    """Represents a user approval request"""
    request_id: str
    step_id: str
    command_name: str
    approval_template: str
    requester: str
    timeout_minutes: int = 5
    created_at: float = field(default_factory=time.time)
    status: ApprovalStatus = ApprovalStatus.PENDING
    response_message: str = ""
    approved_by: str = ""
    approved_at: Optional[float] = None


class RomanApprovalSystem:
    """
    Comprehensive user approval system for Roman Command System
    
    Features:
    - Real-time approval tracking
    - Timeout handling with automatic denial
    - UI integration support
    - Audit logging for compliance
    - Multi-user approval support
    """
    
    def __init__(self, approval_storage_path: str = "/mnt/c/Users/Brandon/AAI/brain/logs/approvals/"):
        self.approval_storage_path = Path(approval_storage_path)
        self.approval_storage_path.mkdir(parents=True, exist_ok=True)
        
        self.pending_approvals: Dict[str, ApprovalRequest] = {}
        self.approval_history: List[ApprovalRequest] = []
        
        self.logger = logging.getLogger(__name__)
        self.approval_callbacks: Dict[str, Callable] = {}
        
        # Load existing approvals on startup
        self._load_approval_state()
        
    def request_approval(self, 
                        step_id: str, 
                        command_name: str,
                        approval_template: str, 
                        requester: str = "AAI_System",
                        timeout_minutes: int = 5) -> str:
        """
        Request user approval for a specific step
        
        Args:
            step_id: Step requiring approval
            command_name: Command being executed
            approval_template: Template message for approval request
            requester: Who is requesting approval
            timeout_minutes: Maximum time to wait for approval
            
        Returns:
            str: Request ID for tracking
        """
        request_id = f"{command_name}_{step_id}_{int(time.time())}"
        
        approval_request = ApprovalRequest(
            request_id=request_id,
            step_id=step_id,
            command_name=command_name,
            approval_template=approval_template,
            requester=requester,
            timeout_minutes=timeout_minutes
        )
        
        self.pending_approvals[request_id] = approval_request
        self._save_approval_state()
        
        # Display approval prompt to user
        self._display_approval_prompt(approval_request)
        
        # Start timeout timer
        timer = threading.Timer(timeout_minutes * 60, self._handle_timeout, [request_id])
        timer.start()
        
        self.logger.info(f"Approval requested for {step_id} in {command_name} (ID: {request_id})")
        
        return request_id
    
    def respond_to_approval(self, 
                           request_id: str, 
                           response: str, 
                           approved_by: str = "User") -> bool:
        """
        Handle user response to approval request
        
        Args:
            request_id: ID of the approval request
            response: User response ('approve', 'deny', etc.)
            approved_by: Who provided the response
            
        Returns:
            bool: True if approved, False if denied
        """
        if request_id not in self.pending_approvals:
            self.logger.error(f"Approval request {request_id} not found")
            return False
            
        approval_request = self.pending_approvals[request_id]
        
        if approval_request.status != ApprovalStatus.PENDING:
            self.logger.warning(f"Approval request {request_id} already processed")
            return approval_request.status == ApprovalStatus.APPROVED
        
        # Process response
        response_lower = response.lower().strip()
        if response_lower in ['approve', 'approved', 'yes', 'y', 'accept']:
            approval_request.status = ApprovalStatus.APPROVED
            approved = True
        elif response_lower in ['deny', 'denied', 'no', 'n', 'reject']:
            approval_request.status = ApprovalStatus.DENIED
            approved = False
        else:
            self.logger.warning(f"Invalid approval response: {response}")
            return False
            
        # Update approval request
        approval_request.response_message = response
        approval_request.approved_by = approved_by
        approval_request.approved_at = time.time()
        
        # Move to history and remove from pending
        self.approval_history.append(approval_request)
        del self.pending_approvals[request_id]
        
        self._save_approval_state()
        
        # Trigger any registered callbacks
        if request_id in self.approval_callbacks:
            try:
                self.approval_callbacks[request_id](approved, approval_request)
                del self.approval_callbacks[request_id]
            except Exception as e:
                self.logger.error(f"Approval callback failed: {e}")
        
        status_msg = "APPROVED" if approved else "DENIED"
        self.logger.info(f"Approval request {request_id} {status_msg} by {approved_by}")
        
        return approved
    
    def wait_for_approval(self, request_id: str, check_interval: float = 1.0) -> bool:
        """
        Wait for approval response (blocking)
        
        Args:
            request_id: ID of approval request to wait for
            check_interval: How often to check for response (seconds)
            
        Returns:
            bool: True if approved, False if denied or timeout
        """
        if request_id not in self.pending_approvals:
            # Check if it's in history
            for approval in self.approval_history:
                if approval.request_id == request_id:
                    return approval.status == ApprovalStatus.APPROVED
            return False
        
        approval_request = self.pending_approvals[request_id]
        timeout_time = approval_request.created_at + (approval_request.timeout_minutes * 60)
        
        while time.time() < timeout_time:
            if request_id not in self.pending_approvals:
                # Approval was processed
                for approval in self.approval_history:
                    if approval.request_id == request_id:
                        return approval.status == ApprovalStatus.APPROVED
                return False
                
            time.sleep(check_interval)
        
        # Timeout occurred
        self._handle_timeout(request_id)
        return False
    
    def register_approval_callback(self, request_id: str, callback: Callable):
        """Register a callback to be called when approval is processed"""
        self.approval_callbacks[request_id] = callback
    
    def get_pending_approvals(self) -> List[ApprovalRequest]:
        """Get all pending approval requests"""
        return list(self.pending_approvals.values())
    
    def get_approval_history(self, limit: int = 50) -> List[ApprovalRequest]:
        """Get approval history"""
        return self.approval_history[-limit:]
    
    def cancel_approval(self, request_id: str) -> bool:
        """Cancel a pending approval request"""
        if request_id in self.pending_approvals:
            approval_request = self.pending_approvals[request_id]
            approval_request.status = ApprovalStatus.DENIED
            approval_request.response_message = "Cancelled by system"
            approval_request.approved_at = time.time()
            
            self.approval_history.append(approval_request)
            del self.pending_approvals[request_id]
            
            self._save_approval_state()
            self.logger.info(f"Approval request {request_id} cancelled")
            return True
        return False
    
    def _display_approval_prompt(self, approval_request: ApprovalRequest):
        """Display approval prompt to user"""
        prompt = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                            🚨 USER APPROVAL REQUIRED 🚨                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Request ID: {approval_request.request_id:<58} ║
║ Command: {approval_request.command_name:<63} ║  
║ Step: {approval_request.step_id:<68} ║
║ Timeout: {approval_request.timeout_minutes} minutes                                                       ║
║ Requested by: {approval_request.requester:<54} ║
╠══════════════════════════════════════════════════════════════════════════════╣

{approval_request.approval_template}

╠══════════════════════════════════════════════════════════════════════════════╣
║ 🎛️  RESPONSE OPTIONS:                                                        ║
║                                                                              ║
║   ✅ approve    - Approve and continue execution                             ║
║   ❌ deny       - Deny and halt execution                                    ║
║   ℹ️  details   - Show more details about this step                         ║
║   ⏰ extend     - Extend timeout by 5 minutes                                ║
║   🚫 cancel     - Cancel the entire operation                                ║
║                                                                              ║
║ 💡 QUICK COMMANDS:                                                           ║
║   To approve: /approve {approval_request.request_id}                         ║
║   To deny:    /deny {approval_request.request_id}                            ║
╚══════════════════════════════════════════════════════════════════════════════╝

⚠️  This approval will timeout in {approval_request.timeout_minutes} minutes if no response is provided.
🔄 Check pending approvals: /list-approvals
"""
        
        # Print to console (in a real system, this would integrate with UI)
        print(prompt)
        
        # Also save to approval log file for reference
        log_file = self.approval_storage_path / f"approval_{approval_request.request_id}.log"
        with open(log_file, 'w') as f:
            f.write(prompt)
            f.write(f"\nCreated at: {time.ctime(approval_request.created_at)}\n")
    
    def _handle_timeout(self, request_id: str):
        """Handle approval timeout"""
        if request_id in self.pending_approvals:
            approval_request = self.pending_approvals[request_id]
            approval_request.status = ApprovalStatus.TIMEOUT
            approval_request.response_message = "Timed out - no response received"
            approval_request.approved_at = time.time()
            
            self.approval_history.append(approval_request)
            del self.pending_approvals[request_id]
            
            self._save_approval_state()
            
            self.logger.warning(f"Approval request {request_id} timed out")
            
            # Trigger callback with timeout
            if request_id in self.approval_callbacks:
                try:
                    self.approval_callbacks[request_id](False, approval_request)
                    del self.approval_callbacks[request_id]
                except Exception as e:
                    self.logger.error(f"Timeout callback failed: {e}")
            
            print(f"\n⏰ APPROVAL TIMEOUT: Request {request_id} has timed out and been automatically denied.\n")
    
    def _save_approval_state(self):
        """Save approval state to disk"""
        try:
            state_file = self.approval_storage_path / "approval_state.json"
            
            # Convert to serializable format
            state = {
                'pending': {
                    rid: {
                        'request_id': req.request_id,
                        'step_id': req.step_id,
                        'command_name': req.command_name,
                        'approval_template': req.approval_template,
                        'requester': req.requester,
                        'timeout_minutes': req.timeout_minutes,
                        'created_at': req.created_at,
                        'status': req.status.value,
                        'response_message': req.response_message,
                        'approved_by': req.approved_by,
                        'approved_at': req.approved_at
                    } for rid, req in self.pending_approvals.items()
                },
                'history': [
                    {
                        'request_id': req.request_id,
                        'step_id': req.step_id,
                        'command_name': req.command_name,
                        'approval_template': req.approval_template,
                        'requester': req.requester,
                        'timeout_minutes': req.timeout_minutes,
                        'created_at': req.created_at,
                        'status': req.status.value,
                        'response_message': req.response_message,
                        'approved_by': req.approved_by,
                        'approved_at': req.approved_at
                    } for req in self.approval_history[-100:]  # Keep last 100
                ]
            }
            
            with open(state_file, 'w') as f:
                json.dump(state, f, indent=2)
                
        except Exception as e:
            self.logger.error(f"Failed to save approval state: {e}")
    
    def _load_approval_state(self):
        """Load approval state from disk"""
        try:
            state_file = self.approval_storage_path / "approval_state.json"
            if not state_file.exists():
                return
                
            with open(state_file, 'r') as f:
                state = json.load(f)
            
            # Load pending approvals
            for rid, req_data in state.get('pending', {}).items():
                req = ApprovalRequest(
                    request_id=req_data['request_id'],
                    step_id=req_data['step_id'],
                    command_name=req_data['command_name'],
                    approval_template=req_data['approval_template'],
                    requester=req_data['requester'],
                    timeout_minutes=req_data['timeout_minutes'],
                    created_at=req_data['created_at'],
                    status=ApprovalStatus(req_data['status']),
                    response_message=req_data['response_message'],
                    approved_by=req_data['approved_by'],
                    approved_at=req_data['approved_at']
                )
                
                # Check if approval has timed out
                if time.time() > req.created_at + (req.timeout_minutes * 60):
                    self._handle_timeout(rid)
                else:
                    self.pending_approvals[rid] = req
            
            # Load history
            for req_data in state.get('history', []):
                req = ApprovalRequest(
                    request_id=req_data['request_id'],
                    step_id=req_data['step_id'],
                    command_name=req_data['command_name'],
                    approval_template=req_data['approval_template'],
                    requester=req_data['requester'],
                    timeout_minutes=req_data['timeout_minutes'],
                    created_at=req_data['created_at'],
                    status=ApprovalStatus(req_data['status']),
                    response_message=req_data['response_message'],
                    approved_by=req_data['approved_by'],
                    approved_at=req_data['approved_at']
                )
                self.approval_history.append(req)
                
        except Exception as e:
            self.logger.error(f"Failed to load approval state: {e}")


# Global approval system instance
_approval_system = None


def get_approval_system() -> RomanApprovalSystem:
    """Get the global approval system instance"""
    global _approval_system
    if _approval_system is None:
        _approval_system = RomanApprovalSystem()
    return _approval_system


def request_user_approval(step_id: str, 
                         command_name: str, 
                         approval_template: str, 
                         timeout_minutes: int = 5) -> bool:
    """
    Convenience function to request user approval
    
    Args:
        step_id: Step requiring approval
        command_name: Command being executed  
        approval_template: Template message for approval
        timeout_minutes: Timeout in minutes
        
    Returns:
        bool: True if approved, False if denied or timeout
    """
    approval_system = get_approval_system()
    request_id = approval_system.request_approval(
        step_id=step_id,
        command_name=command_name,
        approval_template=approval_template,
        timeout_minutes=timeout_minutes
    )
    
    return approval_system.wait_for_approval(request_id)


def respond_to_approval(request_id: str, response: str) -> bool:
    """
    Convenience function to respond to approval request
    
    Args:
        request_id: ID of approval request
        response: User response
        
    Returns:
        bool: True if approved, False if denied
    """
    approval_system = get_approval_system()
    return approval_system.respond_to_approval(request_id, response)


def list_pending_approvals() -> List[ApprovalRequest]:
    """Get list of pending approval requests"""
    approval_system = get_approval_system()
    return approval_system.get_pending_approvals()


# CLI Integration Functions
def cli_approve(request_id: str) -> bool:
    """CLI command to approve a request"""
    return respond_to_approval(request_id, "approve")


def cli_deny(request_id: str) -> bool:
    """CLI command to deny a request"""  
    return respond_to_approval(request_id, "deny")


def cli_list_approvals():
    """CLI command to list pending approvals"""
    pending = list_pending_approvals()
    if not pending:
        print("No pending approval requests.")
        return
        
    print(f"\n📋 PENDING APPROVALS ({len(pending)}):")
    print("=" * 80)
    
    for req in pending:
        elapsed = int((time.time() - req.created_at) / 60)
        remaining = req.timeout_minutes - elapsed
        status = "⏰ EXPIRING SOON" if remaining <= 1 else f"{remaining}min remaining"
        
        print(f"🔸 {req.request_id}")
        print(f"   Command: {req.command_name} | Step: {req.step_id}")
        print(f"   Status: {status} | Requester: {req.requester}")
        print(f"   Created: {elapsed}min ago")
        print()


if __name__ == "__main__":
    # Test the approval system
    approval_sys = RomanApprovalSystem()
    
    # Test approval request
    request_id = approval_sys.request_approval(
        step_id="test_step",
        command_name="test_command", 
        approval_template="This is a test approval request. Do you want to proceed?",
        timeout_minutes=1
    )
    
    print(f"Created approval request: {request_id}")
    print("Waiting 5 seconds then approving...")
    
    time.sleep(5)
    result = approval_sys.respond_to_approval(request_id, "approve")
    print(f"Approval result: {result}")