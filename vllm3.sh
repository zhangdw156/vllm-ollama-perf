export MODEL='qwen3-32b-0625:swift-high'
export DEV=2
export MEM=0.95
export PORT=49008
source /home/fine/uv/vllm/bin/activate
cd /data/finetuning/finetuned-model/
CUDA_VISIBLE_DEVICES=$DEV \
nohup \
vllm serve \
$MODEL \
--enable-reasoning \
--reasoning-parser deepseek_r1 \
--tensor-parallel-size 1 \
--dtype float16 \
--gpu-memory-utilization $MEM \
--host 0.0.0.0 \
--port $PORT \
>/dev/null \
2>&1 \
&
cd -