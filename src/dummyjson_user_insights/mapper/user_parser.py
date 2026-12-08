from ..domain.user import User

def parse_user(data: dict) -> User:
    return User(
        id=data["id"],
        first_name=data["firstName"],
        last_name=data["lastName"],
        email=data["email"],
        username=data["username"],
        latitude=data["address"]["coordinates"]["lat"],
        longitude=data["address"]["coordinates"]["lng"],
    )