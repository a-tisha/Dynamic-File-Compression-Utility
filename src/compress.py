import os
import json
import gzip
import bz2
import lzma
import hashlib
import pathlib
import brotli
import zstandard as zstd
from src.strategy import determine_strategy, CompressionPlan

def generate_sha256(path: str) -> str:
    sha = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            sha.update(block)
    return sha.hexdigest()

def execute_compression(source_path: str, target_path: str = None, operational_mode: str = "auto") -> dict:
    src_path = pathlib.Path(source_path)
    plan = determine_strategy(source_path, operational_mode)
    
    if plan.store_only:
        final_dst = target_path or os.path.join("compressed_files", src_path.name + ".store")
        with open(source_path, 'rb') as fi, open(final_dst, 'wb') as fo:
            fo.write(fi.read())
        return write_manifest_log(source_path, final_dst, plan)

    if plan.codec == "zstd":
        final_dst = target_path or os.path.join("compressed_files", src_path.name + ".zst")
        compressor = zstd.ZstdCompressor(level=plan.level)
        with open(source_path, 'rb') as fi, open(final_dst, 'wb') as fo:
            with compressor.stream_writer(fo) as stream:
                for chunk in iter(lambda: fi.read(plan.chunk_size), b''):
                    stream.write(chunk)

    elif plan.codec == "brotli":
        final_dst = target_path or os.path.join("compressed_files", src_path.name + ".br")
        compressor = brotli.Compressor(quality=plan.level)
        with open(source_path, 'rb') as fi, open(final_dst, 'wb') as fo:
            for chunk in iter(lambda: fi.read(plan.chunk_size), b''):
                fo.write(compressor.process(chunk))
            fo.write(compressor.finish())

    elif plan.codec == "gzip":
        final_dst = target_path or os.path.join("compressed_files", src_path.name + ".gz")
        with open(source_path, 'rb') as fi, gzip.open(final_dst, 'wb', compresslevel=plan.level) as fo:
            for chunk in iter(lambda: fi.read(plan.chunk_size), b''):
                fo.write(chunk)

    elif plan.codec == "bz2":
        final_dst = target_path or os.path.join("compressed_files", src_path.name + ".bz2")
        with open(source_path, 'rb') as fi, bz2.open(final_dst, 'wb', compresslevel=min(9, plan.level)) as fo:
            for chunk in iter(lambda: fi.read(plan.chunk_size), b''):
                fo.write(chunk)

    elif plan.codec == "lzma":
        final_dst = target_path or os.path.join("compressed_files", src_path.name + ".xz")
        with open(source_path, 'rb') as fi, lzma.open(final_dst, 'wb', preset=min(9, plan.level)) as fo:
            for chunk in iter(lambda: fi.read(plan.chunk_size), b''):
                fo.write(chunk)
                
    return write_manifest_log(source_path, final_dst, plan)

def write_manifest_log(src: str, dst: str, plan: CompressionPlan) -> dict:
    manifest_data = {
        "source_file": src,
        "compressed_file": dst,
        "codec_applied": plan.codec,
        "compression_level": plan.level,
        "chunk_allocation": plan.chunk_size,
        "source_sha256": generate_sha256(src),
        "original_bytes": pathlib.Path(src).stat().st_size,
        "compressed_bytes": pathlib.Path(dst).stat().st_size
    }
    with open(dst + ".dfc.json", 'w') as f:
        json.dump(manifest_data, f, indent=2)
    return manifest_data