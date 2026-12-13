import jwt
from datetime import datetime, timedelta, timezone

#server config
SECRET_KEY = "helpdesk"
ALGORITHM ="HS256"

#create jwt login token
def create_access_token(data: dict, expires_delta: timedelta = timedelta(minutes=15)) -> str:

    #copy of data to not mess up original data
    to_encode = data.copy()

    #expiration time
    expire = datetime.now(timezone.utc)+expires_delta
    to_encode.update({"exp":expire})

    #encode and sign the token
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


#decode and verify
def decode_access_token(token: str) -> dict:
    try:
        decode_payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decode_payload

    #time passed, tell user to login agian
    except jwt.ExpiredSignatureError:
        print("Token has expired")
        return None

    #if someone tries to fake token, reject
    except jwt.InvalidSignatureError:
        print("Invalid Token signature or format")
        return None



# Test
user_payload = {"user_id":12, "username": "Jordan"}
token = create_access_token(data=user_payload)

print(f"Generated token: {token}")

decoded_data = decode_access_token(token)
if decoded_data:
    print(f"Successfully Decoded Payload: {decoded_data}")
    print(f"Identified userID: {decoded_data.get('user_id')}")
