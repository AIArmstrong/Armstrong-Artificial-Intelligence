"""
Multi-Video Analyzer Engine
Core analysis engine using OpenRouter + Gemini 2.5 Pro architecture

Based on production-ready patterns from comprehensive PRP research.
Implements parallel video processing with context preservation.
"""

import asyncio
import logging
import json
import time
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse, parse_qs
import aiohttp
from tenacity import retry, wait_exponential, stop_after_attempt

from ..config.openrouter_config import OpenRouterConfig
from ..config.analysis_prompts import AnalysisPrompts
from ...auxiliary.aai_integration.brain_connector import AAIBrainConnector

logger = logging.getLogger(__name__)

class MultiVideoAnalyzer:
    """
    Advanced multi-video analyzer using OpenRouter + Gemini 2.5 Pro
    
    Features:
    - Parallel video processing with context preservation
    - Intelligent retry mechanisms with exponential backoff
    - Cost optimization through batch processing
    - Integration with AAI Brain modules
    """
    
    def __init__(self):
        self.config = OpenRouterConfig()
        self.prompts = AnalysisPrompts()
        self.session = None
        self.brain_connector = AAIBrainConnector()
        
    async def initialize(self):
        """Initialize HTTP session and verify connections"""
        if not self.session:
            self.session = aiohttp.ClientSession(
                timeout=aiohttp.ClientTimeout(total=300)  # 5 minute timeout
            )
        
        await self.verify_connection()
        logger.info("✅ MultiVideoAnalyzer initialized successfully")
    
    async def cleanup(self):
        """Cleanup resources"""
        if self.session:
            await self.session.close()
            self.session = None
    
    async def verify_connection(self) -> bool:
        """Verify OpenRouter API connection"""
        try:
            response = await self._make_api_request(
                endpoint="/auth/key",
                method="GET"
            )
            
            if response.get("data", {}).get("label"):
                logger.info("✅ OpenRouter connection verified")
                return True
            else:
                logger.error("❌ OpenRouter API key verification failed")
                return False
                
        except Exception as e:
            logger.error(f"❌ OpenRouter connection failed: {str(e)}")
            return False
    
    async def health_check(self) -> bool:
        """Health check for monitoring"""
        return await self.verify_connection()
    
    async def analyze_video_batch(
        self,
        video_urls: List[str],
        analysis_type: str = "comprehensive",
        user_prompt: Optional[str] = None,
        session_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Analyze multiple videos in parallel with context preservation
        
        Args:
            video_urls: List of YouTube video URLs
            analysis_type: Type of analysis (comprehensive, quick, vsl_focused)
            user_prompt: Custom analysis prompt
            session_id: Session ID for tracking
        
        Returns:
            Dictionary containing analysis results for all videos
        """
        start_time = time.time()
        
        try:
            logger.info(f"🎬 Starting batch analysis of {len(video_urls)} videos")
            
            # Validate video URLs
            validated_urls = self._validate_youtube_urls(video_urls)
            if len(validated_urls) != len(video_urls):
                logger.warning(f"⚠️ {len(video_urls) - len(validated_urls)} invalid URLs filtered out")
            
            # Generate analysis prompt
            analysis_prompt = self._generate_analysis_prompt(analysis_type, user_prompt)
            
            # Create analysis tasks for parallel execution
            tasks = []
            for i, video_url in enumerate(validated_urls):
                task = self._analyze_single_video(
                    video_url=video_url,
                    analysis_prompt=analysis_prompt,
                    video_index=i,
                    session_id=session_id
                )
                tasks.append(task)
            
            # Execute all tasks in parallel
            logger.info(f"🚀 Executing {len(tasks)} video analysis tasks in parallel")
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Process results and handle exceptions
            successful_results = []
            failed_results = []
            
            for i, result in enumerate(results):
                if isinstance(result, Exception):
                    failed_results.append({
                        "video_url": validated_urls[i],
                        "error": str(result),
                        "video_index": i
                    })
                    logger.error(f"❌ Video {i} analysis failed: {str(result)}")
                else:
                    successful_results.append(result)
                    logger.info(f"✅ Video {i} analysis completed")
            
            processing_time = time.time() - start_time
            
            # Compile final results
            batch_results = {
                "session_id": session_id,
                "analysis_type": analysis_type,
                "total_videos": len(video_urls),
                "successful_analyses": len(successful_results),
                "failed_analyses": len(failed_results),
                "processing_time": processing_time,
                "cost_estimate": self._calculate_cost_estimate(successful_results),
                "results": successful_results,
                "failures": failed_results,
                "metadata": {
                    "model_used": self.config.primary_model,
                    "timestamp": time.time(),
                    "analysis_prompt_hash": hash(analysis_prompt)
                }
            }
            
            logger.info(f"🎉 Batch analysis completed: {len(successful_results)}/{len(video_urls)} successful")
            
            return batch_results
            
        except Exception as e:
            logger.error(f"❌ Batch analysis failed: {str(e)}")
            raise
    
    @retry(
        wait=wait_exponential(multiplier=1, min=1, max=120),
        stop=stop_after_attempt(3)
    )
    async def _analyze_single_video(
        self,
        video_url: str,
        analysis_prompt: str,
        video_index: int,
        session_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Analyze a single video with retry mechanism
        
        Args:
            video_url: YouTube video URL
            analysis_prompt: Analysis prompt to use
            video_index: Index of video in batch
            session_id: Session ID for tracking
        
        Returns:
            Analysis results for the video
        """
        try:
            logger.info(f"🔍 Analyzing video {video_index}: {video_url}")
            
            # Extract video metadata
            video_metadata = await self._extract_video_metadata(video_url)
            
            # Prepare request payload
            messages = [
                {
                    "role": "user",
                    "content": f"""
                    Video URL: {video_url}
                    Video Title: {video_metadata.get('title', 'Unknown')}
                    Duration: {video_metadata.get('duration', 'Unknown')}
                    
                    Analysis Request:
                    {analysis_prompt}
                    
                    Please provide a comprehensive analysis of this video following the requested format.
                    """
                }
            ]
            
            # Make API request to OpenRouter/Gemini
            response = await self._make_analysis_request(
                messages=messages,
                model=self.config.primary_model,
                video_url=video_url
            )
            
            # Process and structure response
            analysis_result = {
                "video_url": video_url,
                "video_index": video_index,
                "session_id": session_id,
                "metadata": video_metadata,
                "analysis": response.get("content"),
                "model_used": self.config.primary_model,
                "timestamp": time.time(),
                "tokens_used": response.get("usage", {}).get("total_tokens", 0),
                "processing_time": response.get("processing_time", 0)
            }
            
            logger.info(f"✅ Video {video_index} analysis completed successfully")
            return analysis_result
            
        except Exception as e:
            logger.error(f"❌ Video {video_index} analysis failed: {str(e)}")
            raise
    
    async def _make_analysis_request(
        self,
        messages: List[Dict[str, str]],
        model: str,
        video_url: str
    ) -> Dict[str, Any]:
        """Make analysis request to OpenRouter/Gemini API"""
        
        payload = {
            "model": model,
            "messages": messages,
            "response_format": {"type": "json_object"},
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        start_time = time.time()
        
        response = await self._make_api_request(
            endpoint="/chat/completions",
            method="POST",
            json_data=payload
        )
        
        processing_time = time.time() - start_time
        
        if "choices" not in response or not response["choices"]:
            raise Exception("Invalid API response: no choices returned")
        
        choice = response["choices"][0]
        
        return {
            "content": choice.get("message", {}).get("content"),
            "usage": response.get("usage", {}),
            "processing_time": processing_time
        }
    
    async def _make_api_request(
        self,
        endpoint: str,
        method: str = "GET",
        json_data: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Make HTTP request to OpenRouter API"""
        
        if not self.session:
            await self.initialize()
        
        url = f"{self.config.base_url}{endpoint}"
        headers = {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": self.config.http_referer,
            "X-Title": self.config.x_title
        }
        
        async with self.session.request(
            method=method,
            url=url,
            json=json_data,
            headers=headers
        ) as response:
            
            if response.status != 200:
                error_text = await response.text()
                raise Exception(f"API request failed: {response.status} - {error_text}")
            
            return await response.json()
    
    def _validate_youtube_urls(self, urls: List[str]) -> List[str]:
        """Validate and filter YouTube URLs"""
        valid_urls = []
        
        for url in urls:
            try:
                parsed = urlparse(url)
                
                # Check if it's a YouTube URL
                if parsed.netloc in ['www.youtube.com', 'youtube.com', 'youtu.be']:
                    # Extract video ID
                    if parsed.netloc == 'youtu.be':
                        video_id = parsed.path[1:]
                    else:
                        query_params = parse_qs(parsed.query)
                        video_id = query_params.get('v', [None])[0]
                    
                    if video_id and len(video_id) == 11:  # YouTube video IDs are 11 characters
                        valid_urls.append(url)
                    else:
                        logger.warning(f"⚠️ Invalid YouTube video ID in URL: {url}")
                else:
                    logger.warning(f"⚠️ Not a YouTube URL: {url}")
                    
            except Exception as e:
                logger.warning(f"⚠️ URL validation failed for {url}: {str(e)}")
        
        return valid_urls
    
    async def _extract_video_metadata(self, video_url: str) -> Dict[str, Any]:
        """Extract basic video metadata"""
        # This is a placeholder - in production, you'd use yt-dlp or YouTube API
        parsed = urlparse(video_url)
        
        if parsed.netloc == 'youtu.be':
            video_id = parsed.path[1:]
        else:
            query_params = parse_qs(parsed.query)
            video_id = query_params.get('v', [None])[0]
        
        return {
            "video_id": video_id,
            "video_url": video_url,
            "title": f"Video {video_id}",  # Placeholder
            "duration": "Unknown",  # Placeholder
            "channel": "Unknown",  # Placeholder
            "upload_date": "Unknown"  # Placeholder
        }
    
    def _generate_analysis_prompt(
        self,
        analysis_type: str,
        user_prompt: Optional[str] = None
    ) -> str:
        """Generate analysis prompt based on type and user input"""
        
        base_prompt = self.prompts.get_prompt(analysis_type)
        
        if user_prompt:
            return f"{base_prompt}\n\nAdditional Instructions:\n{user_prompt}"
        
        return base_prompt
    
    def _calculate_cost_estimate(self, results: List[Dict[str, Any]]) -> float:
        """Calculate estimated cost based on token usage"""
        total_tokens = sum(
            result.get("tokens_used", 0) for result in results
        )
        
        # Gemini 2.5 Pro pricing (approximate)
        cost_per_1k_tokens = 0.0125  # $0.0125 per 1K tokens
        
        return (total_tokens / 1000) * cost_per_1k_tokens