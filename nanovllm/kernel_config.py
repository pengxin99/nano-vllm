import os

_USE_CUSTOM_KERNELS = os.environ.get("NANOVLLM_USE_CUSTOM_KERNELS", "0") == "1"

def use_custom_kernels():
    return _USE_CUSTOM_KERNELS