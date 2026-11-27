#!/usr/bin/env bash
# Start/stop the local prover server on the GPU as a transient user service.
# serve.sh start [MODEL] | stop | status
V=$HOME/claude-scratch/venvs/prover
export HF_HOME=$HOME/claude-scratch/venvs/hf   # model weights live in the backup-excluded venvs dir
case "$1" in
  start) M=${2:-Goedel-LM/Goedel-Prover-V2-8B}
    systemd-run --user --unit=lean-prover --setenv=HF_HOME=$HF_HOME --property=StandardOutput=append:$HOME/claude-scratch/venvs/lean-prover.log \
      --property=StandardError=append:$HOME/claude-scratch/venvs/lean-prover.log \
      $V/bin/vllm serve "$M" --port 8000 --host 127.0.0.1 --max-model-len 40960 \
      --gpu-memory-utilization 0.90 --max-num-seqs 8 --dtype bfloat16 ;;
  stop) systemctl --user stop lean-prover ;;
  status) systemctl --user is-active lean-prover; curl -s 127.0.0.1:8000/v1/models | head -c 300; echo ;;
esac
