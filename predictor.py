import sys
sys.path.append("..")
from config import *
from data_maker import *
import lightgbm as lgb
import pandas as pd
import numpy as np

## load train_data and test_data
train_data = pd.read_csv(Config.train_path)
pred_data = pd.read_csv(Config.pred_path)

## train_feat
train_feat = make_train_set(train_data,pred_data,sub=False)

## predictor
print('Load model to predict')
bst = lgb.Booster(model_file = Config.model_dir + "/lgb_rank_96_0.993386586896.txt")
train_feat.loc[:,'pred'] = bst.predict(train_feat[bst.feature_name()])
result = reshape(train_feat)
result.to_csv(Config.rank_geo_path, index=None)
print(result)
