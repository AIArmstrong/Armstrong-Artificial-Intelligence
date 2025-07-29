"""
Simplified Configuration for YouTube Multi-Video Analyzer
Direct environment variable loading without external dependencies
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """Simple settings class with direct environment variable access"""
    
    def __init__(self):
        # OpenRouter API Configuration
        self.openrouter_api_key = os.getenv("OPENROUTER_API_KEY", "")
        self.openrouter_base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
        
        # Model Configuration
        self.primary_model = os.getenv("PRIMARY_MODEL", "google/gemini-2.5-pro-002")
        self.fallback_model = os.getenv("FALLBACK_MODEL", "google/gemini-2.5-flash-002")
        
        # Application Configuration
        self.app_name = os.getenv("APP_NAME", "YouTube Multi-Video Analyzer")
        self.app_version = os.getenv("APP_VERSION", "1.0.0")
        self.debug = os.getenv("DEBUG", "false").lower() == "true"
        
        # HTTP Configuration
        self.http_referer = os.getenv("HTTP_REFERER", "https://github.com/brandonduncan/AAI")
        self.x_title = os.getenv("X_TITLE", "AAI YouTube Analyzer")
        
        # Storage Configuration
        self.storage_path = os.getenv("STORAGE_PATH", "/mnt/c/Users/Brandon/AAI/tools/youtube-analyzer/storage")
        self.cache_ttl = int(os.getenv("CACHE_TTL", "3600"))
        
        # Processing Configuration
        self.max_concurrent_videos = int(os.getenv("MAX_CONCURRENT_VIDEOS", "10"))
        self.request_timeout = int(os.getenv("REQUEST_TIMEOUT", "300"))
        self.retry_attempts = int(os.getenv("RETRY_ATTEMPTS", "3"))
        
        # Cost Management
        self.max_tokens_per_request = int(os.getenv("MAX_TOKENS_PER_REQUEST", "4000"))
        self.cost_alert_threshold = float(os.getenv("COST_ALERT_THRESHOLD", "10.0"))
        
        # AAI Integration
        self.aai_brain_path = os.getenv("AAI_BRAIN_PATH", "/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain")
        self.claude_md_path = os.getenv("CLAUDE_MD_PATH", "/mnt/c/Users/Brandon/AAI/CLAUDE.md")

# Global settings instance
_settings = None

def get_settings() -> Settings:
    """Get cached settings instance"""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings

# OpenRouter specific configuration
class OpenRouterConfig:
    """OpenRouter API configuration helper"""
    
    def __init__(self, settings: Settings = None):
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