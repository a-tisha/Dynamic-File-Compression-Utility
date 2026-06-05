import argparse
import sys
import time
from src.compress import execute_compression
from src.verify import execute_decompression, verify_checksum_integrity
from src.dict_train import run_dictionary_training

try:
    from src.archive import compress_directory_archive
except ImportError:
    compress_directory_archive = None

def main():
    parser = argparse.ArgumentParser(prog="dfc", description="Dynamic File Compression Suite")
    subparsers = parser.add_subparsers(dest="command")

    comp_parser = subparsers.add_parser("compress")
    comp_parser.add_argument("path")
    comp_parser.add_argument("--mode", choices=["auto", "fast", "balanced", "max"], default="auto")

    decomp_parser = subparsers.add_parser("decompress")
    decomp_parser.add_argument("path")

    ver_parser = subparsers.add_parser("verify")
    ver_parser.add_argument("manifest")

    args = parser.parse_args()

    if args.command == "compress":
        start_time = time.time()
        try:
            log = execute_compression(args.path, operational_mode=args.mode)
            ratio = log["compressed_bytes"] / max(1, log["original_bytes"])
            print(f"📦 EXECUTION SUCCESSFUL: [{log['compressed_file']}]")
            print(f"🔹 Codec: {log['codec_applied']} | Level: {log['compression_level']}")
            print(f"🔹 Ratio: {ratio:.3f} | Elapsed Time: {time.time() - start_time:.4f}s")
        except Exception as error:
            print(f"❌ COMPRESSION EXCEPTION: {str(error)}", file=sys.stderr)

    elif args.command == "decompress":
        try:
            extracted_to = execute_decompression(args.path)
            print(f"✅ DECOMPRESSION SUCCESSFUL: [ {extracted_to} ]")
        except Exception as error:
            print(f"❌ DECOMPRESSION EXCEPTION: {str(error)}", file=sys.stderr)

    elif args.command == "verify":
        try:
            if verify_checksum_integrity(args.manifest):
                print("🔒 CRYPTOGRAPHIC CHECKSUM INTACT.")
            else:
                print("🚨 DATA CORRUPTION ALERT.", file=sys.stderr)
        except Exception as error:
            print(f"❌ SIGNATURE CHECK ERROR: {str(error)}", file=sys.stderr)

if __name__ == "__main__":
    main()