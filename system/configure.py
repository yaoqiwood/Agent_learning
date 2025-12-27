from google.adk.agents import Agent
from google.adk.tools import google_search


class Configure:
    def __init__(self, model) -> None:
        # self.retry_config = self.get_retry_config()
        self.max_retries = 5
        self.model = model

    # def get_retry_config(self):
    #     retry_config = types.HttpRetryOptions(
    #         attempts=5,
    #         exp_base=7,  # Delay multiplier
    #         initial_delay=1,  # Initial delay before first retry (in seconds)
    #         http_status_codes=[429, 500, 503, 504],  # Retry on these HTTP errors
    #     )
    #     return retry_config

    def get_root_agent(self):
        root_agent = Agent(
            name="helpful_assistant",
            model=self.model(max_retries=self.max_retries),
            description="A simple agent that can answer general questions.",
            instruction="You are a helpful assistant. Use Google Search"
            + " for current info or if unsure.",
            tools=[google_search],
        )
        return root_agent
