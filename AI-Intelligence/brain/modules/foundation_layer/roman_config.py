"""
Roman Configuration System - Centralized Configuration Management

This module provides centralized configuration management for the Roman Command System,
replacing hardcoded paths with environment-driven configuration.

Author: AAI Enhanced Implementation
Version: 1.0
Created: 2025-01-23
"""

import os
import json
import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from pathlib import Path

# Load environment variables if available
try:
    from dotenv import load_dotenv
    load_dotenv()
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False


@dataclass
class PathConfiguration:
    """Path configuration for Roman system components"""
    base_path: str
    brain_path: str
    modules_path: str
    instructions_path: str
    standards_path: str
    logs_path: str
    dashboards_path: str
    agents_path: str
    cache_path: str
    research_path: str
    
    def __post_init__(self):
        """Validate all paths exist and are accessible"""
        for field_name, path_value in self.__dict__.items():
            if field_name.endswith('_path'):
                path_obj = Path(path_value)
                if not path_obj.exists():
                    try:
                        path_obj.mkdir(parents=True, exist_ok=True)
                    except PermissionError:
                        logging.warning(f"Cannot create path {path_value} - permission denied")


@dataclass
class DatabaseConfiguration:
    """Database and external service configuration"""
    supabase_url: Optional[str] = None
    supabase_key: Optional[str] = None
    openrouter_api_key: Optional[str] = None
    jina_api_key: Optional[str] = None
    huggingface_token: Optional[str] = None


@dataclass
class ValidationConfiguration:
    """Validation and quality control configuration"""
    min_confidence_threshold: float = 0.70
    max_confidence_threshold: float = 0.95
    target_confidence_threshold: float = 0.85
    validation_timeout_seconds: int = 30
    max_validation_retries: int = 3
    cache_ttl_seconds: int = 300
    openrouter_usage_min_ratio: float = 0.8


@dataclass
class LoggingConfiguration:
    """Logging configuration"""
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    max_log_size_mb: int = 10
    backup_count: int = 5
    enable_console_logging: bool = True


class RomanConfiguration:
    """
    Centralized configuration management for Roman Command System
    
    Provides environment-driven configuration with sensible defaults
    and validation of all settings.
    """
    
    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize Roman configuration
        
        Args:
            config_file: Optional path to JSON configuration file
        """
        self.logger = self._setup_logging()
        self.config_file = config_file
        
        # Load configuration from environment and file
        self.paths = self._load_path_configuration()
        self.database = self._load_database_configuration()
        self.validation = self._load_validation_configuration()
        self.logging_config = self._load_logging_configuration()
        
        # Validate configuration
        self._validate_configuration()
        
        self.logger.info("Roman Configuration initialized successfully")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup basic logging for configuration system"""
        logger = logging.getLogger("roman_configuration")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _load_path_configuration(self) -> PathConfiguration:
        """Load path configuration from environment variables"""
        
        # Base path from environment or default
        base_path = os.getenv("AAI_BASE_PATH", "/mnt/c/Users/Brandon/AAI")
        
        return PathConfiguration(
            base_path=base_path,
            brain_path=os.getenv("AAI_BRAIN_PATH", os.path.join(base_path, "brain")),
            modules_path=os.getenv("AAI_MODULES_PATH", os.path.join(base_path, "brain/modules")),
            instructions_path=os.getenv("AAI_INSTRUCTIONS_PATH", os.path.join(base_path, "brain/instructions")),
            standards_path=os.getenv("AAI_STANDARDS_PATH", os.path.join(base_path, "brain/standards")),
            logs_path=os.getenv("AAI_LOGS_PATH", os.path.join(base_path, "brain/logs")),
            dashboards_path=os.getenv("AAI_DASHBOARDS_PATH", os.path.join(base_path, "dashboards")),
            agents_path=os.getenv("AAI_AGENTS_PATH", os.path.join(base_path, "ottomator-agents")),
            cache_path=os.getenv("AAI_CACHE_PATH", os.path.join(base_path, "brain/cache")),
            research_path=os.getenv("AAI_RESEARCH_PATH", os.path.join(base_path, "research"))
        )
        
    def _load_database_configuration(self) -> DatabaseConfiguration:
        """Load database and external service configuration"""
        return DatabaseConfiguration(
            supabase_url=os.getenv("SUPABASE_URL"),
            supabase_key=os.getenv("SUPABASE_SERVICE_ROLE_KEY"),
            openrouter_api_key=os.getenv("OPENROUTER_API_KEY"),
            jina_api_key=os.getenv("JINA_API_KEY"),
            huggingface_token=os.getenv("HUGGINGFACE_API_TOKEN")
        )
        
    def _load_validation_configuration(self) -> ValidationConfiguration:
        """Load validation configuration"""
        return ValidationConfiguration(
            min_confidence_threshold=float(os.getenv("AAI_MIN_CONFIDENCE", "0.70")),
            max_confidence_threshold=float(os.getenv("AAI_MAX_CONFIDENCE", "0.95")),
            target_confidence_threshold=float(os.getenv("AAI_TARGET_CONFIDENCE", "0.85")),
            validation_timeout_seconds=int(os.getenv("AAI_VALIDATION_TIMEOUT", "30")),
            max_validation_retries=int(os.getenv("AAI_MAX_RETRIES", "3")),
            cache_ttl_seconds=int(os.getenv("AAI_CACHE_TTL", "300")),
            openrouter_usage_min_ratio=float(os.getenv("AAI_OPENROUTER_MIN_RATIO", "0.8"))
        )
        
    def _load_logging_configuration(self) -> LoggingConfiguration:
        """Load logging configuration"""
        return LoggingConfiguration(
            log_level=os.getenv("AAI_LOG_LEVEL", "INFO"),
            log_format=os.getenv("AAI_LOG_FORMAT", "%(asctime)s - %(name)s - %(levelname)s - %(message)s"),
            max_log_size_mb=int(os.getenv("AAI_MAX_LOG_SIZE_MB", "10")),
            backup_count=int(os.getenv("AAI_LOG_BACKUP_COUNT", "5")),
            enable_console_logging=os.getenv("AAI_CONSOLE_LOGGING", "true").lower() == "true"
        )
        
    def _validate_configuration(self) -> None:
        """Validate configuration settings"""
        
        # Validate confidence thresholds
        if not (0.0 <= self.validation.min_confidence_threshold <= 1.0):
            raise ValueError(f"Invalid min_confidence_threshold: {self.validation.min_confidence_threshold}")
            
        if not (0.0 <= self.validation.max_confidence_threshold <= 1.0):
            raise ValueError(f"Invalid max_confidence_threshold: {self.validation.max_confidence_threshold}")
            
        if self.validation.min_confidence_threshold > self.validation.max_confidence_threshold:
            raise ValueError("min_confidence_threshold cannot be greater than max_confidence_threshold")
            
        # Validate timeouts and retries
        if self.validation.validation_timeout_seconds <= 0:
            raise ValueError(f"Invalid validation_timeout_seconds: {self.validation.validation_timeout_seconds}")
            
        if self.validation.max_validation_retries < 0:
            raise ValueError(f"Invalid max_validation_retries: {self.validation.max_validation_retries}")
            
        # Check critical paths exist
        critical_paths = [
            self.paths.base_path,
            self.paths.brain_path,
            self.paths.modules_path
        ]
        
        for path in critical_paths:
            if not Path(path).exists():
                self.logger.warning(f"Critical path does not exist: {path}")
                
    def get_claude_md_path(self) -> str:
        """Get path to Claude.md file"""
        return os.path.join(self.paths.brain_path, "Claude.md")
        
    def get_log_file_path(self, log_name: str) -> str:
        """Get path for a specific log file"""
        return os.path.join(self.paths.logs_path, f"{log_name}.log")
        
    def get_agent_path(self, agent_name: str) -> str:
        """Get path for a specific agent"""
        return os.path.join(self.paths.agents_path, agent_name)
        
    def get_dashboard_path(self, dashboard_name: str) -> str:
        """Get path for a specific dashboard"""
        return os.path.join(self.paths.dashboards_path, f"{dashboard_name}.md")
        
    def get_standards_file_path(self, standards_file: str) -> str:
        """Get path for a specific standards file"""
        return os.path.join(self.paths.standards_path, standards_file)
        
    def export_configuration(self) -> Dict[str, Any]:
        """Export configuration as dictionary for debugging"""
        return {
            "paths": self.paths.__dict__,
            "database": {
                key: "***REDACTED***" if "key" in key or "token" in key else value
                for key, value in self.database.__dict__.items()
            },
            "validation": self.validation.__dict__,
            "logging": self.logging_config.__dict__
        }
        
    def save_configuration(self, file_path: Optional[str] = None) -> None:
        """Save current configuration to JSON file"""
        if not file_path:
            file_path = os.path.join(self.paths.base_path, "roman_config.json")
            
        config_data = self.export_configuration()
        
        with open(file_path, 'w') as f:
            json.dump(config_data, f, indent=2)
            
        self.logger.info(f"Configuration saved to {file_path}")


# Global configuration instance
_global_config: Optional[RomanConfiguration] = None


def get_roman_config(config_file: Optional[str] = None) -> RomanConfiguration:
    """Get global Roman configuration instance"""
    global _global_config
    
    if _global_config is None:
        _global_config = RomanConfiguration(config_file)
        
    return _global_config


def get_path_config() -> PathConfiguration:
    """Get path configuration"""
    return get_roman_config().paths


def get_database_config() -> DatabaseConfiguration:
    """Get database configuration"""
    return get_roman_config().database


def get_validation_config() -> ValidationConfiguration:
    """Get validation configuration"""
    return get_roman_config().validation


# Testing function
def test_roman_configuration():
    """Test Roman configuration system"""
    print("Testing Roman Configuration System...")
    print("=" * 50)
    
    config = get_roman_config()
    
    # Test path configuration
    print("1. Path Configuration:")
    print(f"   Base Path: {config.paths.base_path}")
    print(f"   Brain Path: {config.paths.brain_path}")
    print(f"   Modules Path: {config.paths.modules_path}")
    print(f"   Agents Path: {config.paths.agents_path}")
    
    # Test configuration export
    print("\n2. Configuration Export:")
    export_data = config.export_configuration()
    print(f"   Exported {len(export_data)} configuration sections")
    
    # Test helper methods
    print("\n3. Helper Methods:")
    claude_path = config.get_claude_md_path()
    print(f"   Claude.md Path: {claude_path}")
    
    log_path = config.get_log_file_path("roman_test")
    print(f"   Log Path: {log_path}")
    
    # Test validation
    print("\n4. Validation:")
    try:
        config._validate_configuration()
        print("   ✅ Configuration validation passed")
    except Exception as e:
        print(f"   ❌ Configuration validation failed: {e}")
    
    print("\nRoman Configuration test completed!")
    return config


if __name__ == "__main__":
    test_config = test_roman_configuration()