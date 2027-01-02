"""
<p>Finish with a script 'jsonph_client.py' containing get_json(path, params=None)
that calls the API with timeout=10, returns .json() for status 200, and otherwise raises 
RuntimeError with the status code in the message. Test '/todos/1' (works) and '/todos/9999' 
(error caught and printed) and run it with `python jsonph_client.py`. Submit the script.</p>
"""
import requests

BASE_URL = 'https://jsonplaceholder.typicode.com'


def get_json(path, params=None):
    url = f"{BASE_URL}/{path}"
    response = requests.get(url, params=params, timeout=10)
    if response.status_code == 200:
        return response.json()
    raise RuntimeError(f"Request to {path} failed with status code {response.status_code}")



for path in ('/todos/1', '/todos/9999'):
    try:
        data = get_json(path)
        print(f"{path} -> Data fetched:", data)
    except RuntimeError as err:
        print(f"{path} -> Error:", err)
