from binance.client import Client
from dotenv import load_dotenv
import os

#load environment variables from .env file
load_dotenv()

#get API credentials from environment variables
api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

#Create Binance Client
client = Client(
    api_key,
    api_secret,
    testnet=True
)

#Reusable function to access client
def get_client():
    return client
