import sys
sys.path.append("..")
from config import *
from utils.other import *
from utils.distance import *

traincopy = None
def get_user_week_fre(train, result):
    user_week_fre = traincopy.groupby(["userid","week"],as_index=False)["tracecode"].agg({"user_week_fre":"count"})
    result = pd.merge(result,user_week_fre,on=["userid","week"],how="left")
    return result

def get_user_time_feature(train, result):
    global traincopy
    traincopy = get_data_time_and_distance(train); gc.collect()
    result = get_user_week_fre(train, result); gc.collect()
    return result
