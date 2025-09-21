"""File utilities."""

import os
import re
from pathlib import Path
from typing import Optional


def sanitize_filename(filename: str) -> str:
    """Sanitize filename by removing dangerous characters."""
    # Remove path traversal attempts
    filename = filename.replace("..", "")
    filename = filename.replace("/", "_")
    filename = filename.replace("\\", "_")
    
    # Remove other dangerous characters
    filename = re.sub(r'[<>:"|?*]', "_", filename)
    
    # Remove leading/trailing dots and spaces
    filename = filename.strip(". ")
    
    # Ensure filename is not empty
    if not filename:
        filename = "unnamed"
    
    # Limit length
    if len(filename) > 255:
        name, ext = os.path.splitext(filename)
        filename = name[:250] + ext
    
    return filename


def ensure_dir(path: str) -> None:
    """Ensure directory exists."""
    Path(path).mkdir(parents=True, exist_ok=True)


def get_file_extension(filename: str) -> Optional[str]:
    """Get file extension from filename."""
    return os.path.splitext(filename)[1].lower()


def is_audio_file(filename: str) -> bool:
    """Check if file is an audio file based on extension."""
    audio_extensions = {'.wav', '.mp3', '.m4a', '.mp4', '.ogg', '.flac'}
    return get_file_extension(filename) in audio_extensions
