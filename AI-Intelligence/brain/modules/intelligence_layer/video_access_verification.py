"""
Video Access Verification Module
Implements systematic verification for video content analysis
Prevents substitution errors and ensures confidence alignment

Created: 2025-08-04
Context: Critical learning from Patrick Ellis video analysis error
"""

import logging
from typing import Dict, Optional, Tuple, List
from dataclasses import dataclass
from enum import Enum

logger = logging.getLogger(__name__)


class AccessLevel(Enum):
    """Levels of content access verification"""
    DIRECT_ACCESS = "direct_access"          # 95% confidence
    MULTI_SOURCE_CONFIRMED = "multi_source"  # 75% confidence
    INDIRECT_EVIDENCE = "indirect"           # 50% confidence
    NO_ACCESS = "no_access"                  # 0% confidence


@dataclass
class VideoAccessResult:
    """Result of video access verification attempt"""
    video_id: str
    url: str
    access_level: AccessLevel
    confidence_score: int
    content_verified: bool
    error_message: Optional[str] = None
    alternative_sources: List[str] = None
    
    
class VideoAccessVerifier:
    """
    Verifies video content access and prevents substitution errors
    Implements epistemological framework for content validation
    """
    
    CONFIDENCE_MAP = {
        AccessLevel.DIRECT_ACCESS: 95,
        AccessLevel.MULTI_SOURCE_CONFIRMED: 75,
        AccessLevel.INDIRECT_EVIDENCE: 50,
        AccessLevel.NO_ACCESS: 0
    }
    
    def __init__(self):
        self.verification_log = []
        
    def verify_video_access(self, 
                          video_url: str,
                          access_attempts: List[Dict],
                          search_results: Optional[List[Dict]] = None) -> VideoAccessResult:
        """
        Verify video access and determine appropriate confidence level
        
        Args:
            video_url: Target video URL
            access_attempts: List of access attempt results
            search_results: Optional search results for content identification
            
        Returns:
            VideoAccessResult with verification status and confidence
        """
        video_id = self._extract_video_id(video_url)
        
        # Check direct access attempts
        direct_access = self._check_direct_access(access_attempts)
        if direct_access:
            return VideoAccessResult(
                video_id=video_id,
                url=video_url,
                access_level=AccessLevel.DIRECT_ACCESS,
                confidence_score=self.CONFIDENCE_MAP[AccessLevel.DIRECT_ACCESS],
                content_verified=True
            )
            
        # Check multi-source confirmation
        if search_results:
            multi_source = self._check_multi_source_confirmation(video_id, search_results)
            if multi_source:
                return VideoAccessResult(
                    video_id=video_id,
                    url=video_url,
                    access_level=AccessLevel.MULTI_SOURCE_CONFIRMED,
                    confidence_score=self.CONFIDENCE_MAP[AccessLevel.MULTI_SOURCE_CONFIRMED],
                    content_verified=True,
                    alternative_sources=multi_source
                )
                
        # Check for indirect evidence
        indirect = self._check_indirect_evidence(video_id, search_results)
        if indirect:
            return VideoAccessResult(
                video_id=video_id,
                url=video_url,
                access_level=AccessLevel.INDIRECT_EVIDENCE,
                confidence_score=self.CONFIDENCE_MAP[AccessLevel.INDIRECT_EVIDENCE],
                content_verified=False,
                alternative_sources=indirect
            )
            
        # No access case
        return VideoAccessResult(
            video_id=video_id,
            url=video_url,
            access_level=AccessLevel.NO_ACCESS,
            confidence_score=self.CONFIDENCE_MAP[AccessLevel.NO_ACCESS],
            content_verified=False,
            error_message="Unable to access video content directly. Please provide video topic or content description."
        )
        
    def epistemological_check(self, claim: str, evidence: Dict) -> Tuple[bool, str]:
        """
        Apply epistemological framework to validate claims
        
        Args:
            claim: The claim being made about content
            evidence: Available evidence supporting the claim
            
        Returns:
            Tuple of (is_valid, explanation)
        """
        # Check if we have direct evidence
        if evidence.get('direct_access'):
            return True, "Claim validated through direct content access"
            
        # Check if we have corroborating sources
        if evidence.get('multiple_sources', 0) >= 3:
            return True, "Claim supported by multiple independent sources"
            
        # Check if we're making assumptions
        if evidence.get('inference_based'):
            return False, "Claim based on inference rather than direct evidence"
            
        # Default to uncertainty
        return False, "Insufficient evidence to validate claim"
        
    def generate_strategic_search_query(self, video_id: str, 
                                      potential_topics: List[str]) -> List[str]:
        """
        Generate strategic search queries for video identification
        
        Args:
            video_id: YouTube video ID
            potential_topics: List of potential video topics
            
        Returns:
            List of search queries to try
        """
        queries = []
        
        # Primary pattern: video ID + topic + youtube
        for topic in potential_topics:
            queries.append(f'"{topic}" {video_id} youtube video')
            queries.append(f'{video_id} "{topic}" youtube')
            
        # Fallback pattern: just video ID
        queries.append(f'{video_id} youtube video content')
        
        return queries
        
    def _extract_video_id(self, url: str) -> str:
        """Extract video ID from YouTube URL"""
        import re
        
        patterns = [
            r'(?:v=|/)([a-zA-Z0-9_-]{11})(?:\?|&|$)',
            r'youtu\.be/([a-zA-Z0-9_-]{11})',
            r'embed/([a-zA-Z0-9_-]{11})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
                
        return ""
        
    def _check_direct_access(self, attempts: List[Dict]) -> bool:
        """Check if any attempt achieved direct access"""
        for attempt in attempts:
            if attempt.get('status') == 'success' and attempt.get('content'):
                return True
        return False
        
    def _check_multi_source_confirmation(self, video_id: str, 
                                       search_results: List[Dict]) -> Optional[List[str]]:
        """Check if multiple sources confirm the same content"""
        matching_sources = []
        
        for result in search_results:
            if video_id in result.get('url', '') or video_id in result.get('content', ''):
                matching_sources.append(result.get('url'))
                
        return matching_sources if len(matching_sources) >= 3 else None
        
    def _check_indirect_evidence(self, video_id: str,
                               search_results: Optional[List[Dict]]) -> Optional[List[str]]:
        """Check for indirect evidence about video content"""
        if not search_results:
            return None
            
        indirect_sources = []
        for result in search_results:
            if video_id in str(result):
                indirect_sources.append(result.get('url', 'Unknown source'))
                
        return indirect_sources if indirect_sources else None


def create_video_analysis_protocol() -> Dict[str, str]:
    """
    Create standard protocol for video analysis
    
    Returns:
        Dictionary of protocol steps
    """
    return {
        "step_1": "Attempt direct access via WebFetch/EXA crawling",
        "step_2": "If failed, acknowledge: 'Unable to access video content directly'",
        "step_3": "Use strategic search for identification only",
        "step_4": "Apply confidence scoring based on access level",
        "step_5": "Request user clarification if needed",
        "step_6": "Never substitute similar content for target"
    }


# Example usage for integration
if __name__ == "__main__":
    verifier = VideoAccessVerifier()
    
    # Example verification
    result = verifier.verify_video_access(
        video_url="https://youtu.be/hOqgFNlbrYE",
        access_attempts=[
            {"status": "failed", "error": "403 Forbidden"},
            {"status": "failed", "error": "Timeout"}
        ],
        search_results=[]
    )
    
    print(f"Access Level: {result.access_level.value}")
    print(f"Confidence Score: {result.confidence_score}%")
    print(f"Error Message: {result.error_message}")