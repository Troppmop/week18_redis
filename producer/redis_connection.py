import os
from redis import Redis
from dotenv import load_dotenv

load_dotenv()

REDIS_HOST = os.getenv('REDIS_HOST')

redis_client = Redis(host=REDIS_HOST, port=6379, db=0, decode_responses=True)

