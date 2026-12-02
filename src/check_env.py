"""Print basic information about the Python environment and GPU support."""

import platform
import sys


def print_python_info() -> None:
    print(f"Python version: {platform.python_version()}")
    print(f"Python executable: {sys.executable}")

    # If prefix and base_prefix differ, we are inside a virtual environment.
    in_venv = sys.prefix != sys.base_prefix
    print(f"Inside virtual environment: {in_venv}")


def print_gpu_info() -> None:
    try:
        import torch
    except ImportError:
        print("PyTorch is not installed in this environment.")
        return

    print(f"PyTorch version: {torch.__version__}")

    cuda_available = torch.cuda.is_available()
    print(f"CUDA available: {cuda_available}")

    if not cuda_available:
        return

    print(f"CUDA version (PyTorch build): {torch.version.cuda}")
    print(f"GPU name: {torch.cuda.get_device_name(0)}")

    total_bytes = torch.cuda.get_device_properties(0).total_memory
    print(f"GPU memory: {total_bytes / 1024**3:.1f} GB")

    # Run a small calculation on the GPU to confirm it really works.
    matrix = torch.rand(1000, 1000, device="cuda")
    result = matrix @ matrix
    print(f"Test calculation on GPU: OK (device: {result.device})")


def main() -> None:
    print_python_info()
    print("-" * 40)
    print_gpu_info()


if __name__ == "__main__":
    main()