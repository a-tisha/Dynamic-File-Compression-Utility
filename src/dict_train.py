import random
import pathlib
import zstandard as zstd

def run_dictionary_training(glob_pattern: str = "input_files/*.txt", targeted_dict_size: int = 112 * 1024) -> str:
    sample_paths = list(pathlib.Path(".").glob(glob_pattern))
    if not sample_paths:
        raise FileNotFoundError("No matching files found to train dictionary.")

    training_samples = []
    for path in sample_paths:
        file_bytes = path.read_bytes()
        for _ in range(min(50, len(file_bytes) // 4096)):
            start_index = random.randrange(0, max(1, len(file_bytes) - 4096))
            training_samples.append(file_bytes[start_index:start_index + 4096])

    if not training_samples:
        raise ValueError("Insufficient byte buffers found to complete dictionary training rules.")

    trained_dictionary = zstd.train_dictionary(targeted_dict_size, training_samples)
    dictionary_id = f"zstd_custom_{targeted_dict_size}"
    
    pathlib.Path(f"{dictionary_id}.dict").write_bytes(trained_dictionary.as_bytes())
    return f"{dictionary_id}.dict"