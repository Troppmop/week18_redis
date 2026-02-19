import json

from producer.redis_connection import redis_client
from producer.priority_logic import flag_urgent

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

    redis_client.lpush(name=queue, values=alert)
