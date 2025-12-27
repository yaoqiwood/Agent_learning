from dotenv import load_dotenv
import os

# 从 .env 文件加载环境变量
load_dotenv()

TONGYI_API_KEY = os.getenv("TONGYI_GENERAL_API_KEY")
TONGYI_MODEL_NAME = os.getenv("QWEN_MODEL_NAME")
TONGYI_EMBEDDING_MODEL = os.getenv("QWEN_EMBEDDING_MODEL")
