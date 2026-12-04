from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from settings import envs


def get_llm() -> BaseChatModel:
    return init_chat_model(
        model_provider=envs.MODEL_PROVIDER,
        model=envs.MODEL,
        api_key=envs.OPENAI_API_KEY,
    )
