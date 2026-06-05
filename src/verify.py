import json
import gzip
import bz2
import lzma
import os
import pathlib
import brotli
import zstandard as zstd

def execute_decompression(source_archive: str, destination_target: str = None) -> str:
    src_str = str(source_archive)
    
    if not destination_target:
        base_name = pathlib.Path(source_archive).name
        if base_name.endswith(".zst") or base_name.endswith(".bz2") or base_name.endswith(".br"):
            clean_name = base_name[:-4]
        elif base_name.endswith(".gz") or base_name.endswith(".xz"):
            clean_name = base_name[:-3]
        elif base_name.endswith(".store"):
            clean_name = base_name[:-6]
        else:
            clean_name = base_name + ".extracted"
        destination_target = os.path.join("decompressed_files", clean_name)

    if src_str.endswith(".store"):
        with open(source_archive, 'rb') as fi, open(destination_target, 'wb') as fo:
            fo.write(fi.read())

    elif src_str.endswith(".zst"):
        decompressor = zstd.ZstdDecompressor()
        with open(source_archive, 'rb') as fi, open(destination_target, 'wb') as fo:
            with decompressor.stream_reader(fi) as reader:
                for block in iter(lambda: reader.read(1024 * 1024), b''):
                    fo.write(block)

    elif src_str.endswith(".br"):
        with open(source_archive, 'rb') as fi, open(destination_target, 'wb') as fo:
            fo.write(brotli.decompress(fi.read()))

    elif src_str.endswith(".gz"):
        with gzip.open(source_archive, 'rb') as fi, open(destination_target, 'wb') as fo:
            for block in iter(lambda: fi.read(1024 * 1024), b''):
                fo.write(block)

    elif src_str.endswith(".bz2"):
        with bz2.open(source_archive, 'rb') as fi, open(destination_target, 'wb') as fo:
            for block in iter(lambda: fi.read(1024 * 1024), b''):
                fo.write(block)

    elif src_str.endswith(".xz"):
        with lzma.open(source_archive, 'rb') as fi, open(destination_target, 'wb') as fo:
            for block in iter(lambda: fi.read(1024 * 1024), b''):
                fo.write(block)
    else:
        raise ValueError("Unsupported compression file extension vector mapping.")
        
    return destination_target

def verify_checksum_integrity(manifest_path: str) -> bool:
    from src.compress import generate_sha256
    
    with open(manifest_path, 'r') as f:
        manifest = json.load(f)
        
    archive_file = manifest["compressed_file"]
    temporary_extraction = archive_file + ".verify.tmp"
    
    try:
        execute_decompression(archive_file, temporary_extraction)
        extracted_hash = generate_sha256(temporary_extraction)
        is_valid = extracted_hash == manifest["source_sha256"]
    finally:
        if os.path.exists(temporary_extraction):
            os.remove(temporary_extraction)
            
    return is_valid