import requests
import json
import time
from config import DEEPSEEK_API_KEY, DEEPSEEK_API_URL

class LLMService:
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.api_url = DEEPSEEK_API_URL
        self.max_retries = 3
        self.retry_delay = 2

    def _call_deepseek(self, messages, model="deepseek-chat", temperature=0.7, max_tokens=2000):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }

        last_error = None
        for attempt in range(self.max_retries):
            try:
                print(f"尝试调用DeepSeek API (第{attempt + 1}次)...")
                response = requests.post(
                    f"{self.api_url}/v1/chat/completions",
                    headers=headers,
                    json=data,
                    timeout=30  # 减少超时时间到30秒
                )
                response.raise_for_status()
                print("API调用成功")
                return response.json()
            except requests.exceptions.Timeout as e:
                last_error = f"连接超时 (尝试 {attempt + 1}/{self.max_retries})"
                print(last_error)
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
            except requests.exceptions.ConnectionError as e:
                last_error = f"网络连接失败 (尝试 {attempt + 1}/{self.max_retries})"
                print(last_error)
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
            except requests.exceptions.RequestException as e:
                last_error = f"API请求失败: {str(e)}"
                print(last_error)
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)

        raise Exception(f"DeepSeek API调用失败（已重试{self.max_retries}次）: {last_error}")

    def generate_ppt_outline(self, topic, num_slides=10):
        messages = [
            {"role": "system", "content": "你是一个专业的PPT内容生成助手。请只返回纯JSON，不要包含任何markdown标记或其他文字。"},
            {"role": "user", "content": f"""请为主题"{topic}"生成一个{num_slides}页的PPT大纲。

要求：
1. 第一页是标题页
2. 最后一页是总结页
3. 中间页面包含主要内容
4. 每页包含标题和3-5个要点

请直接返回JSON格式，不要使用markdown代码块：
{{
  "slides": [
    {{"title": "标题", "points": ["要点1", "要点2", "要点3"]}},
    ...
  ]
}}"""}
        ]

        try:
            result = self._call_deepseek(messages, max_tokens=3000)
            content = result['choices'][0]['message']['content']

            # 清理可能的markdown标记
            content = content.strip()
            if content.startswith('```'):
                lines = content.split('\n')
                content = '\n'.join(lines[1:-1] if lines[-1].strip() == '```' else lines[1:])
                content = content.strip()

            return json.loads(content)
        except json.JSONDecodeError as e:
            print(f"JSON解析失败: {e}")
            return self._generate_fallback_outline(topic, num_slides)
        except Exception as e:
            print(f"API调用失败: {e}")
            return self._generate_fallback_outline(topic, num_slides)

    def _generate_fallback_outline(self, topic, num_slides):
        """当API不可用时的备用方案"""
        print("使用离线模板生成PPT大纲...")
        slides = [
            {
                "title": topic,
                "points": [
                    "演讲人：[您的姓名]",
                    "日期：2026年4月",
                    f"主题：{topic}"
                ]
            }
        ]

        # 生成中间页
        for i in range(1, num_slides - 1):
            slides.append({
                "title": f"第{i}部分：{topic}的关键内容",
                "points": [
                    f"关键要点 {i}.1",
                    f"关键要点 {i}.2",
                    f"关键要点 {i}.3",
                    f"关键要点 {i}.4"
                ]
            })

        # 总结页
        slides.append({
            "title": "总结与展望",
            "points": [
                "核心观点回顾",
                "未来发展方向",
                "感谢聆听"
            ]
        })

        return {"slides": slides}

    def summarize_pdf_content(self, text, max_length=500):
        messages = [
            {"role": "system", "content": "你是一个专业的文档摘要助手。"},
            {"role": "user", "content": f"请将以下内容总结为{max_length}字以内的摘要：\n\n{text[:5000]}"}
        ]

        result = self._call_deepseek(messages, max_tokens=1000)
        return result['choices'][0]['message']['content']

    def search_and_organize(self, query):
        messages = [
            {"role": "system", "content": "你是一个专业的信息搜索和整理助手。请只返回纯JSON，不要包含任何markdown标记或其他文字。"},
            {"role": "user", "content": f"""请为查询"{query}"生成详细的内容。

要求：
1. 提供全面的信息
2. 组织成清晰的结构
3. 包含关键要点和详细说明

请直接返回JSON格式，不要使用markdown代码块：
{{
  "title": "主题标题",
  "sections": [
    {{"heading": "章节标题", "content": "详细内容"}},
    ...
  ]
}}"""}
        ]

        result = self._call_deepseek(messages, max_tokens=3000)
        content = result['choices'][0]['message']['content']

        # 清理可能的markdown标记
        content = content.strip()
        if content.startswith('```'):
            lines = content.split('\n')
            content = '\n'.join(lines[1:-1] if lines[-1].strip() == '```' else lines[1:])
            content = content.strip()

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return {"title": query, "sections": [{"heading": "内容", "content": content}]}

    def generate_slide_content(self, title, points):
        messages = [
            {"role": "system", "content": "你是一个专业的PPT内容生成助手。"},
            {"role": "user", "content": f"请为PPT幻灯片标题'{title}'扩展以下要点，使其更详细和专业：\n" + "\n".join(f"- {p}" for p in points)}
        ]

        result = self._call_deepseek(messages, max_tokens=1000)
        return result['choices'][0]['message']['content']
