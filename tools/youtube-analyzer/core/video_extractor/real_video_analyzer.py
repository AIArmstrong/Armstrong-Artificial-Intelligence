#!/usr/bin/env python3
"""
Real YouTube Video Content Analyzer
Uses youtube-transcript-api and yt-dlp for actual video analysis
"""

import json
import logging
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from urllib.parse import urlparse, parse_qs

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent.parent))

from config.simple_settings import get_settings
from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound, TranscriptsDisabled, VideoUnavailable

class RealVideoAnalyzer:
    """Analyzes YouTube videos using real content extraction"""
    
    def __init__(self):
        self.settings = get_settings()
        self.logger = logging.getLogger(__name__)
        
    def extract_video_id(self, url: str) -> Optional[str]:
        """Extract YouTube video ID from various URL formats"""
        try:
            parsed = urlparse(url)
            
            # Handle youtu.be format
            if parsed.netloc == 'youtu.be':
                return parsed.path[1:]  # Remove leading slash
            
            # Handle youtube.com format
            elif parsed.netloc in ['www.youtube.com', 'youtube.com']:
                query_params = parse_qs(parsed.query)
                return query_params.get('v', [None])[0]
            
            return None
            
        except Exception as e:
            self.logger.error(f"Error extracting video ID from {url}: {e}")
            return None
    
    def get_video_metadata(self, video_url: str) -> Dict[str, Any]:
        """Extract video metadata using yt-dlp without downloading"""
        video_id = self.extract_video_id(video_url)
        if not video_id:
            return {"error": "Invalid YouTube URL", "url": video_url}
        
        try:
            # Use yt-dlp to get metadata without downloading
            cmd = [
                sys.executable, "-m", "yt_dlp",
                "--dump-json",
                "--no-download",
                "--no-warnings",
                video_url
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=self.settings.storage_path
            )
            
            if result.returncode == 0:
                metadata = json.loads(result.stdout)
                return {
                    "video_id": video_id,
                    "title": metadata.get("title", "Unknown Title"),
                    "uploader": metadata.get("uploader", "Unknown Channel"),
                    "upload_date": metadata.get("upload_date", "Unknown Date"),
                    "duration": metadata.get("duration", 0),
                    "view_count": metadata.get("view_count", 0),
                    "description": metadata.get("description", ""),
                    "tags": metadata.get("tags", []),
                    "categories": metadata.get("categories", []),
                    "thumbnail": metadata.get("thumbnail", ""),
                    "webpage_url": metadata.get("webpage_url", video_url),
                    "extractor": "yt-dlp",
                    "extraction_timestamp": time.time()
                }
            else:
                return {
                    "error": f"yt-dlp failed: {result.stderr}",
                    "video_id": video_id,
                    "url": video_url
                }
                
        except subprocess.TimeoutExpired:
            return {
                "error": "yt-dlp timeout - video may be restricted",
                "video_id": video_id,
                "url": video_url
            }
        except Exception as e:
            return {
                "error": f"yt-dlp extraction failed: {str(e)}",
                "video_id": video_id,
                "url": video_url
            }
    
    def get_video_transcript(self, video_url: str) -> Dict[str, Any]:
        """Extract video transcript using YouTube Transcript API"""
        video_id = self.extract_video_id(video_url)
        if not video_id:
            return {"error": "Invalid YouTube URL", "url": video_url}
        
        try:
            # Create API instance
            api = YouTubeTranscriptApi()
            
            # Use the simpler fetch method first
            try:
                # Try direct transcript fetch (most common case)
                fetched_transcript = api.fetch(video_id, languages=['en'])
                
                # Convert to raw data format
                transcript_data = fetched_transcript.to_raw_data()
                
                return {
                    "video_id": video_id,
                    "transcript": transcript_data,
                    "language": fetched_transcript.language_code,
                    "is_generated": fetched_transcript.is_generated,
                    "extractor": "youtube-transcript-api",
                    "full_text": " ".join([entry["text"] for entry in transcript_data]),
                    "extraction_timestamp": time.time()
                }
                
            except Exception:
                # Fallback to list method for more control
                transcript_list = api.list(video_id)
            
                # First try English
                try:
                    transcript = transcript_list.find_transcript(['en'])
                    fetched_transcript = transcript.fetch()
                    transcript_data = fetched_transcript.to_raw_data()
                    
                    return {
                        "video_id": video_id,
                        "transcript": transcript_data,
                        "language": transcript.language_code,
                        "is_generated": transcript.is_generated,
                        "extractor": "youtube-transcript-api",
                        "full_text": " ".join([entry["text"] for entry in transcript_data]),
                        "extraction_timestamp": time.time()
                    }
                    
                except NoTranscriptFound:
                    # Try any available language
                    try:
                        transcript = transcript_list.find_generated_transcript(['en'])
                        if transcript:
                            fetched_transcript = transcript.fetch()
                            transcript_data = fetched_transcript.to_raw_data()
                            
                            return {
                                "video_id": video_id,
                                "transcript": transcript_data,
                                "language": transcript.language_code,
                                "is_generated": transcript.is_generated,
                                "extractor": "youtube-transcript-api",
                                "full_text": " ".join([entry["text"] for entry in transcript_data]),
                                "extraction_timestamp": time.time()
                            }
                    except:
                        pass
                    
                    # Try first available transcript
                    available_transcripts = list(transcript_list)
                    if available_transcripts:
                        transcript = available_transcripts[0]
                        fetched_transcript = transcript.fetch()
                        transcript_data = fetched_transcript.to_raw_data()
                        
                        return {
                            "video_id": video_id,
                            "transcript": transcript_data,
                            "language": transcript.language_code,
                            "is_generated": transcript.is_generated,
                            "extractor": "youtube-transcript-api",
                            "full_text": " ".join([entry["text"] for entry in transcript_data]),
                            "extraction_timestamp": time.time()
                        }
                
        except (TranscriptsDisabled, VideoUnavailable):
            return {
                "error": "No transcripts available for this video",
                "video_id": video_id,
                "url": video_url,
                "transcript_available": False
            }
        except Exception as e:
            return {
                "error": f"Transcript extraction failed: {str(e)}",
                "video_id": video_id,
                "url": video_url,
                "transcript_available": False
            }
    
    def analyze_video_content(self, video_url: str) -> Dict[str, Any]:
        """Get comprehensive video analysis combining metadata and transcript"""
        
        print(f"🔍 Analyzing video: {video_url}")
        
        # Get metadata
        print("📊 Extracting metadata...")
        metadata = self.get_video_metadata(video_url)
        
        # Get transcript
        print("📝 Extracting transcript...")
        transcript_data = self.get_video_transcript(video_url)
        
        # Combine results
        analysis = {
            "video_url": video_url,
            "analysis_timestamp": time.time(),
            "metadata": metadata,
            "transcript_data": transcript_data,
            "has_real_content": not metadata.get("error") and not transcript_data.get("error"),
            "content_available": {
                "metadata": not metadata.get("error"),
                "transcript": not transcript_data.get("error")
            }
        }
        
        # Add convenience fields for analysis
        if not metadata.get("error"):
            analysis["title"] = metadata.get("title", "Unknown Title")
            analysis["duration_seconds"] = metadata.get("duration", 0)
            analysis["view_count"] = metadata.get("view_count", 0)
            analysis["uploader"] = metadata.get("uploader", "Unknown Channel")
        
        if not transcript_data.get("error"):
            analysis["transcript_text"] = transcript_data.get("full_text", "")
            analysis["transcript_language"] = transcript_data.get("language", "unknown")
            analysis["is_auto_generated"] = transcript_data.get("is_generated", False)
        
        return analysis
    
    def analyze_multiple_videos(self, video_urls: List[str]) -> List[Dict[str, Any]]:
        """Analyze multiple videos sequentially"""
        
        print(f"🚀 Starting analysis of {len(video_urls)} videos...")
        results = []
        
        for i, url in enumerate(video_urls, 1):
            print(f"\n📹 Video {i}/{len(video_urls)}")
            try:
                analysis = self.analyze_video_content(url)
                results.append(analysis)
                
                if analysis["has_real_content"]:
                    print(f"✅ Successfully extracted content")
                    print(f"   Title: {analysis.get('title', 'Unknown')}")
                    print(f"   Transcript: {'Available' if not analysis['transcript_data'].get('error') else 'Not Available'}")
                else:
                    print(f"⚠️  Limited content extraction")
                    if analysis["metadata"].get("error"):
                        print(f"   Metadata error: {analysis['metadata']['error']}")
                    if analysis["transcript_data"].get("error"):
                        print(f"   Transcript error: {analysis['transcript_data']['error']}")
                        
            except Exception as e:
                print(f"❌ Failed to analyze video {i}: {str(e)}")
                results.append({
                    "video_url": url,
                    "error": f"Analysis failed: {str(e)}",
                    "analysis_timestamp": time.time(),
                    "has_real_content": False
                })
        
        print(f"\n🎉 Analysis complete! {len(results)} videos processed.")
        
        # Summary
        successful = sum(1 for r in results if r.get("has_real_content"))
        with_transcripts = sum(1 for r in results if not r.get("transcript_data", {}).get("error"))
        
        print(f"📊 Summary:")
        print(f"   • {successful}/{len(results)} videos with full content")
        print(f"   • {with_transcripts}/{len(results)} videos with transcripts")
        
        return results

def test_analyzer():
    """Test the real video analyzer"""
    
    # Test URLs
    test_urls = [
        "https://youtu.be/_PxkYZ_4z50?si=8FyIkBJva5K6_dBA",
        "https://youtu.be/Ppu6pJ5yyD4?si=Cd97PXfbKPxQvuYp", 
        "https://youtu.be/p0FERNkpyHE?si=Tn1XAuZo_3LGn-kk"
    ]
    
    analyzer = RealVideoAnalyzer()
    
    print("🧪 Testing Real Video Analyzer")
    print("=" * 50)
    
    # Test single video first
    print("\n🔍 Testing single video extraction...")
    single_result = analyzer.analyze_video_content(test_urls[0])
    
    if single_result["has_real_content"]:
        print(f"✅ Single video test passed!")
        print(f"   Title: {single_result.get('title')}")
        if single_result.get('transcript_text'):
            print(f"   Transcript length: {len(single_result['transcript_text'])} characters")
    else:
        print(f"❌ Single video test failed")
        print(f"   Errors: {single_result}")
    
    print(f"\n🔄 Testing multiple video analysis...")
    results = analyzer.analyze_multiple_videos(test_urls)
    
    # Save results for inspection
    results_file = Path("/mnt/c/Users/Brandon/AAI/tools/youtube-analyzer/test_real_analysis_results.json")
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n💾 Results saved to: {results_file}")
    
    return results

if __name__ == "__main__":
    test_analyzer()