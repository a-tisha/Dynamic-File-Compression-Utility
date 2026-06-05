import math
import mimetypes
from collections import Counter

MAGIC_SIGNATURES = {
    b"\x1F\x8B": "gzip",
    b"\x42\x5A\x68": "bz2",
    b"\xFD\x37\x7A\x58\x5A\x00": "xz",
    b"\x28\xB5\x2F\xFD": "zstd",
    b"\xFF\xD8\xFF": "jpeg",
    b"\x89PNG\r\n\x1a\n": "png"
}

def magic_type(path: str) -> str | None:
    try:
        with open(path, 'rb') as f:
            head = f.read(16)
            for marker, codec in MAGIC_SIGNATURES.items():
                if head.startswith(marker):
                    return codec
    except IOError:
        return None
    return None

def calculate_sample_stats(path: str, block_size: int = 256 * 1024) -> dict:
    try:
        with open(path, 'rb') as f:
            buffer = f.read(block_size)
    except IOError:
        return {"entropy": 0.0, "text_ratio": 0.0, "newlines": 0}

    if not buffer:
        return {"entropy": 0.0, "text_ratio": 0.0, "newlines": 0}

    total_bytes = len(buffer)
    frequency = Counter(buffer)
    
    shannon_entropy = -sum(
        (count / total_bytes) * math.log2(count / total_bytes) 
        for count in frequency.values()
    )
    
    text_bytes = sum(32 <= byte <= 126 or byte in (9, 10, 13) for byte in buffer)
    text_ratio = text_bytes / total_bytes
    newlines = buffer.count(b'\n')

    return {
        "entropy": shannon_entropy,
        "text_ratio": text_ratio,
        "newlines": newlines
    }

def resolve_mime_type(path: str) -> str:
    mime, _ = mimetypes.guess_type(path)
    return mime or "application/octet-stream"