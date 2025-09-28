from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import cached_property, lru_cache
from langchain_openai import ChatOpenAI

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="../.env",
        env_file_encoding="utf-8"
    )

    # OpenAI Settings
    openai_base_url: str = "https://api.openai.com/v1"
    openai_api_key: str
    openai_llm: str = "gpt-4o-mini"

    # Redis Settings
    redis_host: str = "localhost"
    redis_port: int = 6379
    # DB State
    redis_host_state: str = redis_host
    redis_port_state: int = redis_port
    redis_db_state: int = 0
    # History DB
    redis_host_history: str = redis_host
    redis_port_history: int = redis_port
    redis_db_history: int = 1

    @cached_property
    def llm_openai(self) -> ChatOpenAI:
        return ChatOpenAI(
            base_url=self.openai_base_url,
            api_key=self.openai_api_key,
            model=self.openai_llm
        )
    
    @property
    def redis_state_url(self) -> str:
        return f"redis://{self.redis_host_state}:{self.redis_port_state}/{self.redis_db_state}"
    
    @property
    def redis_history_url(self) -> str:
        return f"redis://{self.redis_host_history}:{self.redis_port_history}/{self.redis_db_history}"


@lru_cache
def get_settings() -> Settings:
    return Settings()