from pathlib import Path
import time

LOG_FILE = Path(__file__).resolve().parent / "oauth_flow.log"

CLIENT_ID = "demo_app"
CLIENT_SECRET = "demo_secret"

_token_state = {
    "access_token": None,
    "expires_at": 0.0,
}


def token_endpoint(client_id, client_secret):
    if client_id == "demo_app" and client_secret == "demo_secret":
        token = {
            "access_token": "tok_" + str(time.time()),
            "token_type": "Bearer",
            "expires_in": 3,
        }
        with LOG_FILE.open("a", encoding="utf-8") as log_file:
            log_file.write(
                f"token_request client_id={client_id} "
                f"access_token={token['access_token']} "
                f"expires_in={token['expires_in']}\n"
            )
        return token
    raise PermissionError("Invalid client_id or client_secret")


def get_profile():
    now = time.time()
    if _token_state["access_token"] is None or now >= _token_state["expires_at"]:
        token = token_endpoint(CLIENT_ID, CLIENT_SECRET)
        _token_state["access_token"] = token["access_token"]
        _token_state["expires_at"] = now + token["expires_in"]

    return {
        "user": "student",
        "role": "data_science",
        "access_token": _token_state["access_token"],
    }


def main():
    LOG_FILE.write_text("", encoding="utf-8")

    first_profile = get_profile()
    print("First call:", first_profile)

    time.sleep(4)

    second_profile = get_profile()
    print("Second call:", second_profile)


if __name__ == "__main__":
    main()
