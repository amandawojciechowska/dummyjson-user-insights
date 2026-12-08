from dataclasses import dataclass

@dataclass
class User:
    id: int
    first_name: str
    last_name: str
    email: str
    username: str
    latitude: float
    longitude: float
    country: str | None = None
    favorite_category: str | None = None
