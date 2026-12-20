import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
api_key = os.getenv("API_KEY")


def app(api_key, app_name="Untitled"):
    if api_key=='' or api_key == None:
        print('Configuration error: API_KEY is missing or empty.')
    else:
        print(f'API_KEY for "{app_name}" loaded: True')


if app_name == None or app_name == '':
    app(api_key)
elif isinstance(app_name, str):
    if app_name.isspace():
        app(api_key)
else:
    app(api_key, app_name)