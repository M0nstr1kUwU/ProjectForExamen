from pydantic import BaseModel


class TokenInfo(BaseModel):
    """Модель данных для информации о JWT‑токене"""

    access_token: str
    token_type: str
