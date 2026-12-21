import os, string
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
api_key = os.getenv("API_KEY")


def app(api_key, app_name="Untitled"):
    if api_key=='' or api_key == None:
        print('Configuration error: API_KEY is missing or empty.')
    else:
        print(f'API_KEY for "{app_name}" loaded: True')


if isinstance(app_name, str):
    if app_name == '' or app_name.isspace():
        app(api_key)
    else:
        app(api_key, app_name)
else:
    app(api_key)

