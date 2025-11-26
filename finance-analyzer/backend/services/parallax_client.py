import requests
from typing import Optional

class ParallaxClient:
    """Parallax API 客户端"""
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.model = "deepseek-r1:latest"
    
    def is_connected(self) -> bool:
        """检查 Parallax 服务是否可用"""
        try:
            response = requests.get(
                f"{self.base_url}/api/tags",
                timeout=5
            )
            return response.status_code == 200
        except:
            return False
    
    def generate(
        self, 
        prompt: str, 
        max_tokens: int = 2000,
        temperature: float = 0.7
    ) -> str:
        """生成 AI 响应"""
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": temperature,
                        "num_predict": max_tokens
                    }
                },
                timeout=120
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', '生成失败')
            else:
                return f"AI 调用失败（状态码：{response.status_code}）"
        
        except requests.Timeout:
            return "AI 服务响应超时，请稍后重试"
        except Exception as e:
            return f"AI 服务错误: {str(e)}"

