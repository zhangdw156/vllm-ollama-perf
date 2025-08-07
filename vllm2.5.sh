export MODEL='qwen2.5-32b-0625:swift-xcot'
export DEV=0
export MEM=0.95
export PORT=49009
source /home/fine/uv/vllm/bin/activate
cd /data/finetuning/finetuned-model/
CUDA_VISIBLE_DEVICES=$DEV \
nohup \
vllm serve \
$MODEL \
--tensor-parallel-size 1 \
--dtype float16 \
--gpu-memory-utilization $MEM \
--host 0.0.0.0 \
--port $PORT \
>/dev/null \
2>&1 \
&
cd -