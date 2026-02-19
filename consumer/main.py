from mongo_connection import mongo_client
from redis_connection import redis_client
import datetime
import json

while True:
    
    alert = redis_client.rpop('urgent_queue')
    if alert is None:
        alert = redis_client.rpop('normal_queue')
    if alert is None:
        continue
    alert = json.loads(alert)
    timestamp = datetime.datetime.now()
    alert.update({'insertion_time': timestamp})
    print(f"inserted {alert} to mongo")
    mongo_client.insert_one(alert)
    

    