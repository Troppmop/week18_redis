def flag_urgent(alert):
    if alert['weapons_count'] > 0:
        return True
    if alert['distance_from_fence_m'] <= 50:
        return True
    if alert['people_count'] >= 8:
        return True
    if alert['vehicle_type'] == 'truck':
        return True
    if alert['people_count'] >= 4 and alert['distance_from_fence_m'] <= 150:
        return True
    if alert['vehicle_type'] == 'jeep' and alert['people_count'] <= 3:
        return True

    return False

