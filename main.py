import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
api_key = os.getenv("API_KEY")


def app(app_name, api_key):
    if api_key=='' or api_key is None:
        print('Configuration error: API_KEY is missing or empty.')
    elif app_name=='' or app_name is None:
        print("APP_NAME is missing or Empty")
    else:
        print('API_KEY loaded: True')


app(app_name, api_key)