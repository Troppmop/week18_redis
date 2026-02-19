from fastapi import APIRouter
import dal

router = APIRouter()

@router.get('/analytics/alerts-by-border-and-priority')
def get_alerts_border_priority():
    return dal.border_priority()

@router.get('/analytics/top-urgent-zones')
def get_top_zones():
    return dal.urgent_zones()

@router.get('/analytics/distance-distribution')
def get_distance_distribution():
    return dal.distance()

@router.get('/analytics/low-visibility-high-activity')
def get_low_vis_high_act():
    return dal.visibility()

@router.get('/analytics/hot-zones')
def get_hot_zones():
    pass