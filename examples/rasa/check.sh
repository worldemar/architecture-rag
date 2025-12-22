#!/usr/bin/env bash
set -euo pipefail

step() {
  local message="$1"; shift
  echo -ne "[\e[36m....\e[0m] ${message}"
  if output=$("$@" 2>&1); then
    echo -e "\r[ \e[32mOK\e[0m ] ${message} : \e[36m${output#*$'\n'}\e[0m"
  else
    echo -ne "\r[\e[31mFAIL\e[0m] ${message}"
    echo "${output}"
    exit 1
  fi
}

service="rasa-gpu"
docker_bash_command="docker compose run --rm --entrypoint bash ${service} -lc"


step "nvidia-smi is available in container" ${docker_bash_command} 'which nvidia-smi'
step "At least one GPU is visible from container" ${docker_bash_command} 'nvidia-smi -L | grep -i gpu'

for lib in libcudart.so.11.0 libcublas.so.11 libcudnn.so.8 libcufft.so.10 libcurand.so.10 libcusolver.so.11 libcusparse.so.11
do
    env="LD_LIBRARY_PATH=/usr/local/cuda/lib64:/usr/local/cuda-12.2/lib64:/usr/local/cuda-12.2/targets/x86_64-linux/lib"
    step "Library $lib loadable" ${docker_bash_command} ${env}' python -c "import ctypes; lib = ctypes.CDLL(\"'$lib'\"); assert lib is not None; print(lib)"'
done

step "Python has TensorFlow available" ${docker_bash_command} "TF_CPP_MIN_LOG_LEVEL=3 python -c \"import tensorflow as tf; assert tf is not None; print(tf)\""

step "Python TensorFlow detects at least one GPU" ${docker_bash_command} "TF_CPP_MIN_LOG_LEVEL=3 python -c \"import tensorflow as tf; g=tf.config.list_physical_devices('GPU'); assert len(g) > 0; print(g)\""
