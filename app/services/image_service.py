import requests
import os
from io import BytesIO
from PIL import Image

class ImageService:
    def __init__(self):
        self.unsplash_key = os.getenv("UNSPLASH_ACCESS_KEY", "")
        self.pexels_key = os.getenv("PEXELS_API_KEY", "")
        self.cache_dir = "uploads/images"
        os.makedirs(self.cache_dir, exist_ok=True)

    def search_and_download_image(self, query, theme="tech"):
        """搜索并下载主题相关图片"""
        # 根据主题调整搜索关键词
        theme_keywords = {
            "tech": f"{query} technology artificial intelligence digital",
            "business": f"{query} business professional corporate",
            "education": f"{query} education learning study",
            "professional": f"{query} professional modern"
        }

        search_query = theme_keywords.get(theme, query)

        # 尝试使用Pexels（免费且无需注册）
        image_path = self._download_from_pexels(search_query)

        if not image_path:
            # 如果失败，使用本地占位图
            image_path = self._create_placeholder_image(theme)

        return image_path

    def _download_from_pexels(self, query):
        """从Pexels下载图片（免费API）"""
        try:
            # Pexels API不需要密钥也能使用（有限制）
            url = f"https://api.pexels.com/v1/search?query={query}&per_page=1&orientation=landscape"

            headers = {}
            if self.pexels_key and self.pexels_key != "your_pexels_key_here":
                headers["Authorization"] = self.pexels_key

            response = requests.get(url, headers=headers, timeout=10)

            if response.status_code == 200:
                data = response.json()
                if data.get("photos") and len(data["photos"]) > 0:
                    photo_url = data["photos"][0]["src"]["large"]

                    # 下载图片
                    img_response = requests.get(photo_url, timeout=10)
                    if img_response.status_code == 200:
                        # 保存图片
                        filename = f"theme_{hash(query) % 10000}.jpg"
                        filepath = os.path.join(self.cache_dir, filename)

                        with open(filepath, 'wb') as f:
                            f.write(img_response.content)

                        return filepath
        except Exception as e:
            print(f"Pexels下载失败: {e}")

        return None

    def _create_placeholder_image(self, theme):
        """创建主题色占位图"""
        theme_colors = {
            "tech": (26, 35, 126),
            "business": (13, 71, 161),
            "education": (56, 142, 60),
            "professional": (69, 90, 100)
        }

        color = theme_colors.get(theme, (100, 100, 100))

        # 创建渐变图片
        width, height = 1200, 675
        img = Image.new('RGB', (width, height))
        pixels = img.load()

        for y in range(height):
            # 垂直渐变
            ratio = y / height
            r = int(color[0] + (255 - color[0]) * ratio * 0.3)
            g = int(color[1] + (255 - color[1]) * ratio * 0.3)
            b = int(color[2] + (255 - color[2]) * ratio * 0.3)

            for x in range(width):
                pixels[x, y] = (r, g, b)

        filename = f"placeholder_{theme}.jpg"
        filepath = os.path.join(self.cache_dir, filename)
        img.save(filepath, 'JPEG', quality=85)

        return filepath

    def get_icon_for_theme(self, theme):
        """获取主题图标（使用emoji或简单图形）"""
        icons = {
            "tech": "🤖",
            "business": "💼",
            "education": "📚",
            "professional": "📊"
        }
        return icons.get(theme, "📄")
