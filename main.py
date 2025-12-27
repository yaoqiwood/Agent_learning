from system.configure import Configure
from utils.models import get_tongyi_model

# from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner

# from google.genai import types

if __name__ == "__main__":

    # model = get_tongyi_model()
    # print(model.invoke("你好"))
    configure = Configure(model=get_tongyi_model)
    agent = configure.get_root_agent()
    runner = InMemoryRunner(agent=agent)
    print("✅ Runner created.")
