from langchain_community.chat_models import ChatTongyi
from utils.conf import TONGYI_API_KEY, TONGYI_MODEL_NAME, TONGYI_EMBEDDING_MODEL
from langchain_community.embeddings import DashScopeEmbeddings


def get_tongyi_model(temperature=0.7, max_retries=5):
    model = ChatTongyi(
        model_name=TONGYI_MODEL_NAME,
        api_key=TONGYI_API_KEY,
        model_kwargs={
            "temperature": temperature,
        },
        max_retries=max_retries,
    )
    return model


def get_embedding_model():
    model = DashScopeEmbeddings(
        model=TONGYI_EMBEDDING_MODEL,
        api_key=TONGYI_API_KEY,
    )
    return model
