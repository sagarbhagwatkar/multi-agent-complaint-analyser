import os
from typing import List, Optional
from pathlib import Path


def list_text_files(directory: str) -> List[str]:
    """List all .txt files in the given directory."""
    directory_path = Path(directory)
    if not directory_path.exists():
        raise ValueError(f"Directory not found: {directory}")
    
    return [
        str(f) for f in directory_path.glob("*.txt")
        if f.is_file()
    ]


def read_text_file(filepath: str) -> Optional[str]:
    """Read content from a text file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return None