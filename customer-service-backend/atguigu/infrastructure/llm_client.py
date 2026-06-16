"""
LLM客户端
"""
#最新调用方式：init_chat_model()
#基础包-三方包-自定义包（PEP8规范）
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

from atguigu.config.settings import settings

#引用自定义包——将根目录标记为源代码根目录
llm_client:BaseChatModel = init_chat_model(
    model=settings.llm_model,
    model_provider="openai",
    base_url = settings.llm_base_url,
    api_key = settings.llm_api_key,
    temperature=0,
    timeout = 120,
)


if __name__ == "__main__":
    response = llm_client.invoke("你好")
    print(response.content)










