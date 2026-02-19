import json
from mongo_connection import mongo_client
from redis_connection import redis_client

def border_priority():
    data = redis_client.get(name='border_priority')
    if data is None:
        data = mongo_client.aggregate([{'$group':{'_id':'$border', 'border_count': {'$count': {'priority': 'URGENT'}}}}]).to_list()
        redis_client.set(name='border_priority', value=data)
    else:
        data = json.loads(data)
    return data

def urgent_zones():
    data = json.loads(redis_client.get(name='urgent_zones'))
    if data is None:
        data = mongo_client.aggregate({'$group':{'_id':'$zone', 'zone_count': {'$count': {'priority': 'URGENT'}}},'$sort':{'zone_count':-1}, '$limit': 5}).to_list()
        redis_client.set(name='urgent_zones', value=data)
    
    return data

def distance():
    data = json.loads(redis_client.get(name='distance'))
    if data is None:
        data = mongo_client.aggregate({'$bucket':{
            'groupBy':'$distance_from_fence_m',
            'boundaries':[1,301,801,1501],
            'output': {
                'close': '$sum',
                'middle': '$sum',
                'far': '$sum'
            }
        }}).to_list()
        redis_client.set(name='distance', value=data)
    return data

def visibility():
    data = json.loads(redis_client.get(name='visibility'))
    if data is None:
        data = mongo_client.find({'visibility':{'$lte':0.5},'priority':'URGENT'}).to_list()
        redis_client.set(name='visibility', value=data)
    
    return data

def hot_zones():
    data = json.loads(redis_client.get(name='urgent_zones'))
    if data is None:
        data = mongo_client.aggregate({'$group':{'_id':'$zone', 'zone_count': {'$count': {'priority': 'URGENT', 'distance_from_fence_m': {'$lte': 300}}}}}).to_list()
        redis_client.set(name='urgent_zones', value=data)
    
    return data