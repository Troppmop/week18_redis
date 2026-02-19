import json

from redis_connection import redis_client
from priority_logic import flag_urgent

print("container started")

with open('data/border_alerts.json') as file:
    content = json.loads(file.read())

for alert in content:
    if flag_urgent(alert):
        alert.update({'priority':'URGENT'})
    else:
        alert.update({'priority':'NORMAL'})

    if alert['priority'] == 'URGENT':
        queue = 'urgent_queue'
    if alert['priority'] == 'NORMAL':
        queue = 'normal_queue'

    redis_client.lpush(queue, json.dumps(alert).encode('utf-8'))
    print(f"pushed to redis que {alert}")