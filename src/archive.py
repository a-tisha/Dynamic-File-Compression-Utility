import tarfile
import pathlib
import os
import zstandard as zstd

def compress_directory_archive(folder_path: str, compression_level: int = 6) -> str:
    source_dir = pathlib.Path(folder_path)
    output_archive_path = os.path.join("compressed_files", source_dir.name + ".tar.zst")
    
    zstd_context = zstd.ZstdCompressor(level=compression_level)
    
    with open(output_archive_path, 'wb') as raw_file:
        with zstd_context.stream_writer(raw_file) as zstd_stream:
            with tarfile.open(mode="w|", fileobj=zstd_stream) as tar:
                tar.add(str(source_dir), arcname=source_dir.name)
                
    return output_archive_path