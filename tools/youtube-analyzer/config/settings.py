"""
Configuration Settings for YouTube Multi-Video Analyzer
Centralized configuration management with environment variable support
"""

import os
from typing import Optional
from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings(BaseSettings):
    """Application settings with environment variable support"""
    
    # API Configuration
    openrouter_api_key: str = Field(..., env="OPENROUTER_API_KEY")
    openrouter_base_url: str = Field(
        default="https://openrouter.ai/api/v1",
        env="OPENROUTER_BASE_URL"
    )
    
    # Model Configuration
    primary_model: str = Field(
        default="google/gemini-2.5-pro-002",
        env="PRIMARY_MODEL"
    )
    fallback_model: str = Field(
        default="google/gemini-2.5-flash-002", 
        env="FALLBACK_MODEL"
    )
    
    # Application Configuration
    app_name: str = Field(default="YouTube Multi-Video Analyzer", env="APP_NAME")
    app_version: str = Field(default="1.0.0", env="APP_VERSION")
    debug: bool = Field(default=False, env="DEBUG")
    
    # HTTP Configuration
    http_referer: str = Field(
        default="https://github.com/brandonduncan/AAI",
        env="HTTP_REFERER"
    )
    x_title: str = Field(default="AAI YouTube Analyzer", env="X_TITLE")
    
    # Storage Configuration
    storage_path: str = Field(
        default="/mnt/c/Users/Brandon/AAI/tools/youtube-analyzer/storage",
        env="STORAGE_PATH"
    )
    cache_ttl: int = Field(default=3600, env="CACHE_TTL")  # 1 hour in seconds
    
    # Processing Configuration
    max_concurrent_videos: int = Field(default=10, env="MAX_CONCURRENT_VIDEOS")
    request_timeout: int = Field(default=300, env="REQUEST_TIMEOUT")  # 5 minutes
    retry_attempts: int = Field(default=3, env="RETRY_ATTEMPTS")
    
    # Cost Management
    max_tokens_per_request: int = Field(default=4000, env="MAX_TOKENS_PER_REQUEST")
    cost_alert_threshold: float = Field(default=10.0, env="COST_ALERT_THRESHOLD")  # $10
    
    # AAI Integration
    aai_brain_path: str = Field(
        default="/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain",
        env="AAI_BRAIN_PATH"
    )
    claude_md_path: str = Field(
        default="/mnt/c/Users/Brandon/AAI/CLAUDE.md",
        env="CLAUDE_MD_PATH"
    )
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()

# OpenRouter specific configuration
class OpenRouterConfig:
    """OpenRouter API configuration helper"""
    
    def __init__(self, settings: Optional[Settings] = None):
        self.settings = settings or get_settings()
    
    @property
    def api_key(self) -> str:
        return self.settings.openrouter_api_key
    
    @property
    def base_url(self) -> str:
        return self.settings.openrouter_base_url
    
    @property
    def primary_model(self) -> str:
        return self.settings.primary_model
    
    @property
    def fallback_model(self) -> str:
        return self.settings.fallback_model
    
    @property
    def http_referer(self) -> str:
        return self.settings.http_referer
    
    @property
    def x_title(self) -> str:
        return self.settings.x_title
    
    @property
    def max_tokens(self) -> int:
        return self.settings.max_tokens_per_request
    
    def get_headers(self) -> dict:
        """Get standard request headers"""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": self.http_referer,
            "X-Title": self.x_title
        }

# Analysis prompt templates
class AnalysisPrompts:
    """Analysis prompt templates for different analysis types"""
    
    COMPREHENSIVE_PROMPT = """
    Please provide a comprehensive analysis of this YouTube video including:
    
    1. **Main Themes & Topics**: Identify and describe the primary themes discussed
    2. **Key Points**: Extract the most important points and insights
    3. **Speaker's Perspective**: Analyze the presenter's viewpoint and expertise
    4. **Content Structure**: Outline how the content is organized
    5. **Target Audience**: Identify the intended audience
    6. **Actionable Insights**: Extract practical takeaways
    7. **Supporting Evidence**: Note any data, examples, or case studies mentioned
    8. **Emotional Tone**: Assess the overall emotional tone and delivery style
    
    Please format your response as valid JSON with the following structure:
    {
        "themes": [{"name": "theme_name", "description": "description", "confidence": 0.0-1.0}],
        "key_points": ["point1", "point2", ...],
        "speaker_perspective": "analysis of speaker's viewpoint",
        "content_structure": "description of content organization",
        "target_audience": "audience description",
        "actionable_insights": ["insight1", "insight2", ...],
        "supporting_evidence": ["evidence1", "evidence2", ...],
        "emotional_tone": "tone description",
        "confidence_score": 0.0-1.0
    }
    """
    
    QUICK_PROMPT = """
    Please provide a quick analysis of this YouTube video focusing on:
    
    1. **Main Topic**: What is the primary subject?
    2. **Key Takeaways**: 3-5 most important points
    3. **Speaker's Stance**: What position does the speaker take?
    4. **Value Proposition**: What value does this content provide?
    
    Format as JSON:
    {
        "main_topic": "topic description",
        "key_takeaways": ["takeaway1", "takeaway2", ...],
        "speaker_stance": "stance description",
        "value_proposition": "value description",
        "confidence_score": 0.0-1.0
    }
    """
    
    VSL_FOCUSED_PROMPT = """
    Analyze this YouTube video from a Video Sales Letter (VSL) perspective:
    
    1. **Hook & Attention**: How does it grab attention?
    2. **Problem Identification**: What problem does it address?
    3. **Solution Presentation**: How is the solution presented?
    4. **Social Proof**: What credibility elements are used?
    5. **Call to Action**: What action is the viewer prompted to take?
    6. **Persuasion Techniques**: What psychological triggers are used?
    7. **Structure Analysis**: How is the sales message structured?
    
    Format as JSON:
    {
        "hook_attention": "description of hook strategy",
        "problem_identification": "problem description",
        "solution_presentation": "solution presentation analysis",
        "social_proof": ["proof_element1", "proof_element2", ...],
        "call_to_action": "CTA description",
        "persuasion_techniques": ["technique1", "technique2", ...],
        "structure_analysis": "structure breakdown",
        "vsl_effectiveness_score": 0.0-1.0
    }
    """
    
    def get_prompt(self, analysis_type: str) -> str:
        """Get prompt template by analysis type"""
        prompts = {
            "comprehensive": self.COMPREHENSIVE_PROMPT,
            "quick": self.QUICK_PROMPT,
            "vsl_focused": self.VSL_FOCUSED_PROMPT
        }
        
        return prompts.get(analysis_type, self.COMPREHENSIVE_PROMPT)