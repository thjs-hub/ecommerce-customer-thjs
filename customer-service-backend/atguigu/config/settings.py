"""
把.env文件信息收集到配置类
"""
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# 项目根目录
#parents,加s
PROJECT_ROOT_DIR = Path(__file__).resolve().parents[2]

# .env文件路径
ENV_FILE_PATH = PROJECT_ROOT_DIR / ".env"

#利用pydantic可以做配置信息做类型校验、配置信息类型做转换
class Settings(BaseSettings):
    llm_model:str
    llm_base_url:str
    llm_api_key:str
    commerce_api_base_url:str
    database_url:str
    app_host:str
    app_port:int
    # 配置信息, 从.env文件中读取变量；识别中文；参数2：env定义的变量如果settings没有接，忽略不报错
    #实例必须赋值变量，变量必须叫model_config，否则报错
    model_config = SettingsConfigDict(env_file=ENV_FILE_PATH,env_file_encoding="utf-8",extra="ignore")

# 创建配置类对象
settings = Settings()   #type:ignore
#忽视格式问题，不飘黄


if __name__ == "__main__":
    print(settings.llm_model)


