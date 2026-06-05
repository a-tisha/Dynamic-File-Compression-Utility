# 📦 Dynamic File Compression Utility

A high-performance, professional-grade data engineering utility built with Python to analyze byte streams, map data entropy metrics, and dynamically compress data using optimal lossless algorithms. This project serves as a comprehensive portfolio piece demonstrating data structures and algorithms (DSA), memory-safe binary streaming, and modular software architecture.

---

## 🚀 Overview

The **Dynamic File Compression Utility** solves the operational challenge of manual codec tuning and high cloud storage/egress costs. Traditional tools use a single compression algorithm for all files, which results in poor efficiency—already-compressed media gets re-compressed needlessly, while highly structured data loses out on max-density optimization.

This architecture resolves those operational bottlenecks through a smart, content-aware routing engine. By reading initial file headers and computing real-time Shannon Entropy on data blocks, the system automatically chooses the best lossless codec (`zstd`, `brotli`, `gzip`, `bz2`, or `lzma`) and custom chunk configurations to maximize compaction ratio and speed without manual intervention.

### ✨ Key Features
* **Magic Byte Header Analysis**: Instantly inspects the initial 16 bytes of a file block to detect pre-compressed binaries (`.zip`, `.gz`, `.png`, `.jpeg`), avoiding redundant processing overhead.
* **Shannon Entropy Matrix**: Programmatically calculates byte distribution balance and ASCII character ratios on chunk slices to classify highly structured text corpora vs random binaries.
* **Asynchronous Policy Router**: Maps file characteristics dynamically against configuration constraints to support `fast`, `max`, and balanced `auto` optimization modes.
* **Memory-Safe Buffered Streaming**: Implements chunk-based, low-overhead binary streaming loops, allowing the application to compress large datasets without causing memory allocation spikes.
* **Cryptographic Verification**: Automatically generates independent metadata manifest files (`.dfc.json`) containing original byte sizes, codec parameters, and secure SHA-256 validation hashes.
* **Directory Tree Archiver**: Packs multi-file directory structures cleanly into high-density, sequential tar stream containers before data blocks hit the compression layer.

---

## 🛠️ Tech Stack
* **Language**: Python 3.11+
* **Compression Drivers**: `zstandard` (High-throughput Zstd), `brotli` (Density-focused Brotli)
* **Standard Codecs**: `gzip` (DEFLATE), `bz2` (Burrows-Wheeler), `lzma` (LZMA/XZ)
* **Validation Framework**: `pytest` (To enforce validation test coverage)
* **Metadata Format**: JSON-driven configuration payloads tracking performance metrics

---

## 🏗️ Project Structure
```text
Dynamic-File-Compression-Utility/
├── input_files/               # Source storage sandbox for uncompressed assets
├── compressed_files/          # Output targets for encoded archives and manifests
├── decompressed_files/        # Destination directory for verified extractions
├── outputs/                   # Performance diagnostic telemetry logs
├── src/                       # Modular Python compression backend logic
│   ├── detector.py            # Entropy tracking and magic byte signature analyzer
│   ├── strategy.py            # Rule engine mapping file attributes to code presets
│   ├── compress.py            # Streaming multi-codec chunked data encoders
│   ├── verify.py              # Cryptographic validation and decoding managers
│   ├── dict_train.py          # Fixed-pattern domain text data dictionary trainers
│   ├── archive.py             # Multi-file directory tar block streaming pipeline
│   └── test_dfc.py            # Pytest assertion suites for round-trip data validation
├── main.py                    # Ergonomic Command-Line Interface (CLI) entry point
├── requirements.txt           # Project dependencies tracking boundaries
├── .gitignore                 # Files excluded from version control tracking
└── README.md                  # Comprehensive portfolio system documentation