import os
import sys
import platform
import codecs
import pandas as pd
import numpy as np
import re
import gc
import math
import string
import pickle
import logging
logging.basicConfig(format='%(asctime)s : %(levelname)s : %(message)s', datefmt='%Y-%m-%d %H:%M:%S %p', level=logging.INFO)
from tqdm import tqdm
from functools import partial
import warnings
warnings.filterwarnings('ignore')
import geohash

class Config():
    ## 主目录
    data_dir = "G:/Projects/iot"
    
    ## 原始数据
    train_path = data_dir + "/data/train.csv"
    test_path = data_dir + "/data/test.csv"
    pred_path = data_dir + "/data/pred.csv"
    location_path = data_dir + "/data/location_data.csv"
    pre_data_path = data_dir + "/data/pred_set.csv"
   
    ## 缓存数据
    cache_dir = data_dir + "/cache"
    
    ## 模型数据
    model_dir = data_dir + "/model"
    
    ## 输出结果
    rank_geo_path = data_dir +'/result/pred_res_geo.csv'
    rank_id_temp_path = data_dir +'/result/pred_res_temp_id.csv'
    rank_id_path = data_dir +'/result/pred_res_id.csv'
    
    ## 标志变量
    flag = True
    dump = False
