import os
from dotenv import load_dotenv

# Загружаем .env, который лежит в корневой папке проекта
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, ".."))
env_path = os.path.join(project_root, ".env")

load_dotenv(env_path)

# Теперь переменные доступны по всему backend
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.0-flash")
GZ_API_KEY = os.getenv("GZ_API_KEY")
