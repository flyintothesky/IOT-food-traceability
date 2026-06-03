import sys
sys.path.append("..")
from config import *
from utils.other import *
from utils.distance import *

traincopy = None

def get_week_fre(train, result):
    week_fre = traincopy.groupby("week",as_index=False)["tracecode"].agg({"week_fre":"count"})
    result = pd.merge(result,week_fre,on="week",how="left")
    return result

def get_time_feature(train, result):
    global traincopy
    traincopy = get_data_time_and_distance(train); gc.collect()
    result = get_week_fre(train, result); gc.collect()
    return result
