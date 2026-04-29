"""Fetch and process YouTube video transcripts."""

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound


def get_video_id(url: str) -> str:
    """Extract video ID from a YouTube URL."""
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    if "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    raise ValueError(f"Could not extract video ID from URL: {url}")


def fetch_transcript(video_url_or_id: str, language: str = "en") -> list[dict]:
    """
    Fetch the transcript for a YouTube video.

    Returns a list of segments: [{"text": str, "start": float, "duration": float}]
    """
    video_id = (
        video_url_or_id
        if "youtube" not in video_url_or_id and "youtu.be" not in video_url_or_id
        else get_video_id(video_url_or_id)
    )

    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=[language])
        return transcript
    except TranscriptsDisabled:
        raise ValueError(f"Transcripts are disabled for video: {video_id}")
    except NoTranscriptFound:
        raise ValueError(f"No transcript found for video: {video_id} in language: {language}")


def transcript_to_text(transcript: list[dict]) -> str:
    """Join transcript segments into a single plain-text string."""
    return " ".join(segment["text"] for segment in transcript)
