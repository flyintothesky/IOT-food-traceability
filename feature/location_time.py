import sys
sys.path.append("..")
from config import *
from utils.other import *
from utils.distance import *

traincopy = None
def get_sloc_week_fre(train, result):
    sloc_week_fre = traincopy.groupby(["week","geohashed_start_loc"],as_index=False)["tracecode"].agg({"sloc_week_fre":"count"})
    result = pd.merge(result,sloc_week_fre,on=["week","geohashed_start_loc"],how="left")
    return result

def get_eloc_week_fre(train, result):
    eloc_week_fre = traincopy.groupby(["week","geohashed_end_loc"],as_index=False)["tracecode"].agg({"eloc_week_fre":"count"})
    result = pd.merge(result,eloc_week_fre,on=["week","geohashed_end_loc"],how="left")
    return result

def get_sloc_eloc_week_fre(train, result, user=True):
    sloc_eloc_week_fre = traincopy.groupby(["week","geohashed_end_loc","geohashed_start_loc"],as_index=False)["tracecode"].agg({"sloc_eloc_week_fre":"count"})
    result = pd.merge(result,sloc_eloc_week_fre,on=["week","geohashed_end_loc","geohashed_start_loc"],how="left")
    return result

def get_eloc_week_dis(train, result):
    eloc_week = traincopy.groupby("geohashed_end_loc",as_index=False)["week"].agg({"eloc_weekmean":np.mean})
    result = pd.merge(result,eloc_week,on="geohashed_end_loc",how="left")
    return result

def get_location_time_feature(train, result):
    global traincopy
    traincopy = get_data_time_and_distance(train)
    result = get_sloc_week_fre(train, result); gc.collect()
    result = get_eloc_week_fre(train, result); gc.collect()
    result = get_sloc_eloc_week_fre(train, result); gc.collect()
    result = get_eloc_week_dis(train, result); gc.collect()
    return result
