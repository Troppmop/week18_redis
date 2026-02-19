from mongo_connection import mongo_client
from redis_connection import redis_client
import datetime
import json

while True:
    try:
        alert = json.loads(redis_client.rpop('urgent_queue'))
    finally:
        alert = json.loads(redis_client.rpop('normal_queue'))

    timestamp = datetime.datetime.now().strftime()
    alert.update({'insertion_time': timestamp})
    mongo_client.insert_one(alert)

    