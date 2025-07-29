"""
Neural Messaging System
Provides standardized real-time cross-module communication infrastructure.
"""

from typing import Dict, Any, List, Callable, Optional
import time
import logging
from queue import Queue, Empty
from threading import Lock, Thread
from dataclasses import dataclass
from enum import Enum


class MessageType(Enum):
    """Types of messages that can be sent between modules."""
    STATE_UPDATE = "state_update"
    PERFORMANCE_METRIC = "performance_metric"
    VALIDATION_RESULT = "validation_result"
    CREATIVE_INSIGHT = "creative_insight"
    EMOTIONAL_STATE = "emotional_state"
    INTROSPECTION_REPORT = "introspection_report"
    TRIGGER_ACTIVATION = "trigger_activation"
    HEALTH_STATUS = "health_status"
    RESEARCH_REQUEST = "research_request"
    CONFIGURATION_UPDATE = "configuration_update"


@dataclass
class NeuralMessage:
    """Standard message format for inter-module communication."""
    sender: str
    recipient: str  # Can be 'broadcast' for all modules
    message_type: MessageType
    payload: Dict[str, Any]
    timestamp: float
    priority: int = 5  # 1-10, higher is more urgent
    requires_response: bool = False
    correlation_id: Optional[str] = None


class NeuralMessagingSystem:
    """Centralized messaging system for neural module communication."""
    
    def __init__(self):
        self.logger = logging.getLogger("neural.messaging")
        self.message_queue = Queue()
        self.subscribers: Dict[str, List[Callable]] = {}
        self.message_history: List[NeuralMessage] = []
        self.lock = Lock()
        self.is_running = False
        self.worker_thread = None
        self.response_handlers: Dict[str, Callable] = {}
        
    def start(self):
        """Start the messaging system worker thread."""
        self.is_running = True
        self.worker_thread = Thread(target=self._process_messages, daemon=True)
        self.worker_thread.start()
        self.logger.info("Neural Messaging System started")
        
    def stop(self):
        """Stop the messaging system."""
        self.is_running = False
        if self.worker_thread:
            self.worker_thread.join(timeout=5)
        self.logger.info("Neural Messaging System stopped")
        
    def subscribe(self, module_name: str, handler: Callable, message_types: List[MessageType] = None):
        """Subscribe a module to receive messages."""
        with self.lock:
            if module_name not in self.subscribers:
                self.subscribers[module_name] = []
            
            # Store handler with message type filter
            handler_info = {
                'handler': handler,
                'message_types': message_types or list(MessageType)
            }
            self.subscribers[module_name].append(handler_info)
            self.logger.info(f"Module {module_name} subscribed to messaging system")
            
    def unsubscribe(self, module_name: str):
        """Unsubscribe a module from messages."""
        with self.lock:
            if module_name in self.subscribers:
                del self.subscribers[module_name]
                self.logger.info(f"Module {module_name} unsubscribed from messaging system")
                
    def send_message(self, message: NeuralMessage):
        """Send a message to the queue for processing."""
        self.message_queue.put(message)
        self.logger.debug(f"Message queued from {message.sender} to {message.recipient}")
        
        # Store in history
        with self.lock:
            self.message_history.append(message)
            if len(self.message_history) > 10000:
                self.message_history = self.message_history[-10000:]
                
    def broadcast(self, sender: str, message_type: MessageType, payload: Dict[str, Any], priority: int = 5):
        """Broadcast a message to all subscribers."""
        message = NeuralMessage(
            sender=sender,
            recipient="broadcast",
            message_type=message_type,
            payload=payload,
            timestamp=time.time(),
            priority=priority
        )
        self.send_message(message)
        
    def send_direct(self, sender: str, recipient: str, message_type: MessageType, 
                   payload: Dict[str, Any], priority: int = 5, requires_response: bool = False) -> Optional[str]:
        """Send a direct message to a specific module."""
        correlation_id = f"{sender}_{recipient}_{int(time.time() * 1000)}"
        message = NeuralMessage(
            sender=sender,
            recipient=recipient,
            message_type=message_type,
            payload=payload,
            timestamp=time.time(),
            priority=priority,
            requires_response=requires_response,
            correlation_id=correlation_id if requires_response else None
        )
        self.send_message(message)
        return correlation_id if requires_response else None
        
    def register_response_handler(self, correlation_id: str, handler: Callable):
        """Register a handler for a response to a specific message."""
        with self.lock:
            self.response_handlers[correlation_id] = handler
            
    def _process_messages(self):
        """Worker thread to process messages from the queue."""
        while self.is_running:
            try:
                message = self.message_queue.get(timeout=0.1)
                self._deliver_message(message)
            except Empty:
                continue
            except Exception as e:
                self.logger.error(f"Error processing message: {e}")
                
    def _deliver_message(self, message: NeuralMessage):
        """Deliver a message to appropriate subscribers."""
        delivered_count = 0
        
        with self.lock:
            # Handle broadcast messages
            if message.recipient == "broadcast":
                for module_name, handler_infos in self.subscribers.items():
                    if module_name != message.sender:  # Don't send to self
                        for handler_info in handler_infos:
                            if message.message_type in handler_info['message_types']:
                                try:
                                    handler_info['handler'](message)
                                    delivered_count += 1
                                except Exception as e:
                                    self.logger.error(f"Error delivering message to {module_name}: {e}")
                                    
            # Handle direct messages
            else:
                if message.recipient in self.subscribers:
                    for handler_info in self.subscribers[message.recipient]:
                        if message.message_type in handler_info['message_types']:
                            try:
                                response = handler_info['handler'](message)
                                delivered_count += 1
                                
                                # Handle response if required
                                if message.requires_response and message.correlation_id:
                                    if message.correlation_id in self.response_handlers:
                                        self.response_handlers[message.correlation_id](response)
                                        del self.response_handlers[message.correlation_id]
                            except Exception as e:
                                self.logger.error(f"Error delivering message to {message.recipient}: {e}")
                                
        self.logger.debug(f"Message delivered to {delivered_count} handlers")
        
    def get_message_history(self, module_name: Optional[str] = None, 
                          message_type: Optional[MessageType] = None,
                          limit: int = 100) -> List[NeuralMessage]:
        """Get message history with optional filters."""
        with self.lock:
            filtered_messages = self.message_history
            
            if module_name:
                filtered_messages = [m for m in filtered_messages 
                                   if m.sender == module_name or m.recipient == module_name]
            
            if message_type:
                filtered_messages = [m for m in filtered_messages 
                                   if m.message_type == message_type]
                
            return filtered_messages[-limit:]
            
    def get_statistics(self) -> Dict[str, Any]:
        """Get messaging system statistics."""
        with self.lock:
            stats = {
                "total_messages": len(self.message_history),
                "queue_size": self.message_queue.qsize(),
                "subscribers": list(self.subscribers.keys()),
                "message_types": {}
            }
            
            # Count messages by type
            for message in self.message_history:
                msg_type = message.message_type.value
                stats["message_types"][msg_type] = stats["message_types"].get(msg_type, 0) + 1
                
            return stats


# Global messaging system instance
neural_messaging = NeuralMessagingSystem()