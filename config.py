import os
from dotenv import load_dotenv

load_dotenv()

# DeepSeek API配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = os.getenv("DEEPSEEK_API_URL")

# 文件路径配置
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")
OUTPUT_FOLDER = os.getenv("OUTPUT_FOLDER", "output")
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", 52428800))

# 允许的文件扩展名
ALLOWED_EXTENSIONS = {'pdf'}

# Flask配置
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")