FROM rasa/rasa:3.6.20-full

# Goal: keep the upstream Rasa image, but add the minimal NVIDIA CUDA user-space
# libraries needed for TensorFlow GPU (while the host provides the actual NVIDIA kernel driver via `--gpus all`).
#
# Why:
# - `nvidia-smi` working in a container proves GPU passthrough is OK.
# - TensorFlow still needs CUDA runtime libs (cudart, cuDNN, cuBLAS, etc) inside
#   the container or it will fall back to CPU with "Cannot dlopen some GPU libraries".

# Rasa runs as a non-root user by default; switch to root to install apt packages.
USER root

# 1) Add NVIDIA CUDA apt repository (Ubuntu 22.04 base in rasa/rasa:3.6.20-full).
# NVIDIA uses ubuntu2204 (no dot), so we strip dots from VERSION_ID.
RUN set -eux \
    && apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl gnupg \
    && rm -rf /var/lib/apt/lists/* \
    && distribution="$(. /etc/os-release; echo "${ID}${VERSION_ID}" | tr -d '.')" \
    && curl -fsSLo /tmp/cuda-keyring.deb "https://developer.download.nvidia.com/compute/cuda/repos/${distribution}/x86_64/cuda-keyring_1.1-1_all.deb" \
    && dpkg -i /tmp/cuda-keyring.deb \
    && rm -f /tmp/cuda-keyring.deb

# 2) Install CUDA 11.8 user-space runtime
# For python-tensorflow to work - provide libcudnn8
# For whatever reason, rasa also wants libcublas-12-0, so we provide that as well
RUN set -eux \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
        cuda-toolkit-11-8 \
        libcudnn8 \
        libcublas-12-0 \
    && rm -rf /var/lib/apt/lists/*

# 3) Refresh the dynamic linker cache so Python/TensorFlow can discover libs without
# needing an explicit LD_LIBRARY_PATH override in every command.
RUN ldconfig

# 5) Return to upstream non-root user for runtime.
USER 1001

