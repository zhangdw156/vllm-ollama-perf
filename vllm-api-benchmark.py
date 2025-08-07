import requests
import time
import logging
import json

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# vLLM API 配置
VLLM_API_URL = "http://39.99.248.145:16039/v1/chat/completions"  # vLLM默认端口
REQUEST_COUNT = 10  # 总请求次数

# 请求参数
payload ={
    "model": "qwen2.5-32b-0625:swift-xcot",
    "messages": [
        {
            "role": "user",
            "content": "玄武门之变结束的当天，李世民在深夜写下一段独白，你觉得他会写什么？"
        }
    ],
    "temperature": 0.6,
    "top_p": 0.95,
    "top_k": 20,
    "max_tokens": 100
}

def main():
    logger.info(f"测试模型: {payload['model']}")
    logger.info(f"输入提示: {payload['messages']}")
    logger.info(f"总请求次数: {REQUEST_COUNT}\n")

    all_tokens_per_second = []

    for i in range(REQUEST_COUNT):
        logger.info(f"=== 请求 {i+1}/{REQUEST_COUNT} ===")
        
        try:
            # 记录开始时间
            start_time = time.time()
            
            # 发送请求到vLLM API
            response = requests.post(VLLM_API_URL, json=payload)
            
            # 记录结束时间
            end_time = time.time()
            elapsed_time = end_time - start_time
            
            # 解析响应
            if response.status_code == 200:
                result = response.json()
                
                # 提取生成的token数量（vLLM返回格式可能不同，需根据实际情况调整）
                generated_text = result["choices"][0]['message']['content']
                # 简单估算token数量（实际应该使用tokenizer）
                estimated_tokens = len(generated_text)
                
                # 计算性能指标
                tokens_per_second = estimated_tokens / elapsed_time if elapsed_time > 0 else 0
                all_tokens_per_second.append(tokens_per_second)
                
                logger.info(f"生成时间: {elapsed_time:.2f}秒")
                logger.info(f"估算生成token数量: {estimated_tokens}")
                logger.info(f"本次请求每秒生成token数量: {tokens_per_second:.2f}")
            else:
                logger.error(f"请求失败，状态码: {response.status_code}")
                logger.error(f"错误信息: {response.text}")
        
        except Exception as e:
            logger.error(f"请求过程中发生异常: {str(e)}")
        
        logger.info("")  # 空行分隔

    # 计算平均性能
    if all_tokens_per_second:
        average_tokens_per_second = sum(all_tokens_per_second) / len(all_tokens_per_second)
        logger.info(f"=== 性能汇总 ===")
        logger.info(f"总请求次数: {REQUEST_COUNT}")
        logger.info(f"平均每秒生成token数量: {average_tokens_per_second:.2f}")
    else:
        logger.warning("没有成功完成的请求，无法计算平均性能。")

if __name__ == "__main__":
    main()    