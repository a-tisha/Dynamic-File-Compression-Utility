import os
import pathlib
from src.compress import execute_compression
from src.verify import verify_checksum_integrity, execute_decompression

def test_text_roundtrip(tmp_path):
    sample_text = "log_line_entry: operational status metrics normal\n" * 500
    source_file = tmp_path / "test_sample.txt"
    source_file.write_text(sample_text)
    
    output_archive = tmp_path / "test_sample.txt.zst"
    manifest_log = output_archive.with_suffix(".zst.dfc.json")
    
    execute_compression(str(source_file), str(output_archive), operational_mode="auto")
    
    assert os.path.exists(str(output_archive))
    assert verify_checksum_integrity(str(manifest_log))

def test_binary_store_roundtrip(tmp_path):
    fake_png_data = b"\x89PNG\r\n\x1a\n" + os.urandom(5000)
    source_file = tmp_path / "image_asset.png"
    source_file.write_bytes(fake_png_data)
    
    output_archive = tmp_path / "image_asset.png.store"
    
    execute_compression(str(source_file), str(output_archive), operational_mode="auto")
    extracted_target = execute_decompression(str(output_archive))
    
    assert pathlib.Path(extracted_target).read_bytes() == fake_png_data
    if os.path.exists(extracted_target):
        os.remove(extracted_target)