from dataclasses import dataclass
from src.detector import magic_type, calculate_sample_stats, resolve_mime_type

@dataclass
class CompressionPlan:
    codec: str
    level: int
    chunk_size: int
    store_only: bool

def determine_strategy(path: str, operational_mode: str = "auto") -> CompressionPlan:
    detected_magic = magic_type(path)
    
    if detected_magic in {"gzip", "bz2", "xz", "zstd", "jpeg", "png"}:
        return CompressionPlan(codec="store", level=0, chunk_size=0, store_only=True)

    mime_type = resolve_mime_type(path)
    stats = calculate_sample_stats(path)
    
    is_textual = stats["text_ratio"] > 0.7 and stats["entropy"] < 7.7

    if operational_mode == "fast":
        return CompressionPlan(codec="zstd", level=3, chunk_size=1024 * 1024, store_only=False)
    
    if operational_mode == "max":
        return CompressionPlan(codec="lzma", level=7, chunk_size=2 * 1024 * 1024, store_only=False)

    if "text" in mime_type or is_textual or mime_type in {"application/json", "text/csv"}:
        return CompressionPlan(codec="zstd", level=8, chunk_size=4 * 1024 * 1024, store_only=False)
        
    if mime_type.startswith("image/") or mime_type.startswith("video/"):
        return CompressionPlan(codec="store", level=0, chunk_size=0, store_only=True)

    return CompressionPlan(codec="zstd", level=6, chunk_size=2 * 1024 * 1024, store_only=False)