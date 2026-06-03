import sys
sys.path.append("..")
from config import *
from utils.other import *
from utils.distance import *

traincopy = None

def get_sloc_week_fre(train, result):
    user_sloc_week_fre = traincopy.groupby(["userid","week","geohashed_start_loc"],as_index=False)["tracecode"].agg({"user_sloc_week_fre":"count"})
    result = pd.merge(result,user_sloc_week_fre,on=["userid","week","geohashed_start_loc"],how="left")
    return result

def get_eloc_week_fre(train, result):
    user_eloc_week_fre = traincopy.groupby(["userid","week","geohashed_end_loc"],as_index=False)["tracecode"].agg({"user_eloc_week_fre":"count"})
    result = pd.merge(result,user_eloc_week_fre,on=["userid","week","geohashed_end_loc"],how="left")
    return result

def get_sloc_in_user_weekcount(train, result):
    sloc_in_user_weekcount = traincopy.groupby(["userid","geohashed_start_loc"],as_index=False)["week"].agg({"sloc_in_user_weekcount":lambda x: np.size(np.unique(x))})
    result = pd.merge(result,sloc_in_user_weekcount,on=["userid","geohashed_start_loc"],how="left")
    return result

def get_user_location_time_feature(train, result):
    global traincopy
    traincopy = get_data_time_and_distance(train); gc.collect()
    result = get_sloc_week_fre(train, result); gc.collect()
    result = get_eloc_week_fre(train, result); gc.collect()
    result = get_sloc_in_user_weekcount(train, result); gc.collect()
    return result
