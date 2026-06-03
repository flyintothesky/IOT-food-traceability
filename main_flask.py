import sys
sys.path.append("..")
from config import *
from data_maker import *
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from collections import OrderedDict
import lightgbm as lgb
import pandas as pd
import numpy as np
import os

app = Flask(__name__, static_folder='', static_url_path='')

@app.route('/')
def index():
    return 'Welcome to iResearch!By chenlei'

@app.route('/iot')
def index_iot():
    return render_template('index.html')

@app.route('/iot/upload', methods=['POST', 'GET'])
def upload():
    if request.method == 'POST':
       f = request.files['file']
       basepath = os.path.dirname(__file__)  # 当前文件所在路径
       
       upload_path = os.path.join(basepath, 'data',secure_filename(f.filename))  #注意：没有的文件夹一定要先创建，不然会提示没有该路径
       f.save(upload_path)
#        return redirect(url_for('upload'))
       return 'upload success...'
#     return render_template('upload.html')

@app.route('/iot/preprocess')
def preprocess():
    f = open(Config.pre_data_path, "r") 
    outfile = open(Config.pred_path, "w")
    g_set = set() 
    b_set = set() 
    a_set = set() 
    for line in f:
        trace_list = line.split(",")
        trace_code = (trace_list)[0]
        userid = (trace_list)[1]
        usertype = (trace_list)[2]
        productid = (trace_list)[3]
        starttime = (trace_list)[4].strip('\n')
        geo_start= 'geohashed_start_loc'
        geo_end = 'geohashed_end_loc'
        geo_end_keep = ""
        a_set.add(userid)
        if trace_code == "tracecode" :
           listStr = [trace_code, str(userid), str(usertype), str(productid), starttime, geo_start,geo_end]
           trace_line = ','.join(listStr)
           outfile.write(trace_line+'\n')
        elif userid != "" :
             f_location = open(Config.location_path, "r")   
             f2 = f_location.readlines()
             for line in f2:
                 trace_list = line.split(",")
                 ep_id = (trace_list)[0]
                 geohascode = (trace_list)[3]
                 if ep_id == userid:
                    if usertype == 'ProduceEnterprise':
                       usertype = 0
                    elif usertype == 'CirculationEnterprise':
                         usertype = 1
                    else:
                         usertype = 2  
                    listStr = [trace_code, str(userid), str(usertype), str(productid), starttime, geohascode.strip('\n'),geo_end_keep]
                    trace_line = ','.join(listStr)
                    outfile.write(trace_line+'\n')
                    g_set.add(userid)
    b_set = a_set - g_set
    missing_len = len(b_set)
    return missing_len
    
@app.route('/iot/predict_end')
def predictor():
    if (preprocess()) == 1:
       train_data = pd.read_csv(Config.train_path)
       pred_data = pd.read_csv(Config.pred_path)
       train_feat = make_train_set(train_data,pred_data,sub=False)
       bst = lgb.Booster(model_file = Config.model_dir + "/lgb_rank_96_0.993386586896.txt")
       train_feat.loc[:,'pred'] = bst.predict(train_feat[bst.feature_name()])
       result = reshape(train_feat)
       result.to_csv(Config.rank_geo_path, index=None)
       return 'Finish Predict...'
    else: 
       return 'Predict failing...' 

@app.route('/iot/geotoid')
def geotoid():
    f = open(Config.rank_geo_path, "r") 
    outfile = open(Config.rank_id_temp_path, "w")
    for line in f:
      trace_list = line.split(",")
      trace_code = (trace_list)[0]
      ep_t_1 = (trace_list)[1]
      ep_t_2 = (trace_list)[2]
      ep_t_3 = (trace_list)[3]
      
#       if trace_code == "tracecode" :
#            listStr = [trace_code, ep_t_1, ep_t_2, ep_t_3]
#            trace_line = ','.join(listStr)
#            outfile.write(trace_line)
      
      if ep_t_2 == "" and ep_t_3.strip('\n') == "":
         f_location = open(Config.location_path, "r")   
         f2 = f_location.readlines()
         for line in f2:
             trace_list = line.split(",")
             ep_id = (trace_list)[0]
             geohascode = (trace_list)[3]
             if geohascode.strip('\n') == ep_t_1:
                listStr = [trace_code, ep_id, ep_t_2, ep_t_3]
                trace_line = ','.join(listStr)
                outfile.write(trace_line)
                  
      elif ep_t_2 != "" and ep_t_3.strip('\n') == "":
            f_location = open(Config.location_path, "r")   
            f2 = f_location.readlines()
            for line in f2:
                trace_list = line.split(",")
                ep_id = (trace_list)[0]
                geohascode = (trace_list)[3]
                if geohascode.strip('\n') == ep_t_1:
                   listStr = [trace_code, ep_id]
                   trace_line = ','.join(listStr)
                   f_location = open(Config.location_path, "r")   
                   f2 = f_location.readlines()
                   for line in f2:
                       trace_list = line.split(",")
                       ep_id = (trace_list)[0]
                       geohascode = (trace_list)[3]
                       if geohascode.strip('\n') == ep_t_2:
                          listStr1 = [trace_line, ep_id, ep_t_3]
                          trace_line1 = ','.join(listStr1)
                          outfile.write(trace_line1)
    
      elif ep_t_2 != "" and ep_t_3.strip('\n') != "":
            f_location = open(Config.location_path, "r")   
            f2 = f_location.readlines()
            for line in f2:
                trace_list = line.split(",")
                ep_id = (trace_list)[0]
                geohascode = (trace_list)[3]

                if geohascode.strip('\n') == ep_t_1:
                   listStr = [trace_code, ep_id]
                   trace_line = ','.join(listStr)
                  
                   f_location = open(Config.location_path, "r")   
                   f2 = f_location.readlines()
                   for line in f2:
                       trace_list = line.split(",")
                       ep_id = (trace_list)[0]
                       geohascode = (trace_list)[3]
                       if geohascode.strip('\n') == ep_t_2:
                          listStr1 = [trace_line, ep_id]
                          trace_line1 = ','.join(listStr1)
                         
                          f_location = open(Config.location_path, "r")   
                          f2 = f_location.readlines()
                          for line in f2:
                              trace_list = line.split(",")
                              ep_id = (trace_list)[0]
                              geohascode = (trace_list)[3]
                              if geohascode.strip('\n')==ep_t_3.strip('\n'):
                                listStr2 = [trace_line1, ep_id]
                                trace_line2 = ','.join(listStr2)
                                outfile.write(trace_line2+"\n")
    outfile.close() 
    return 1    

@app.route('/iot/combine')
def combine():
   data = OrderedDict()
   DPAIR = slice(1)
   MSG = slice(1,None)
   outfile=open(Config.rank_id_path, "w") 
   listStr1 = ['tracecode', 'top1', 'top2', 'top3']
   trace_line1 = ','.join(listStr1)
   outfile.write(trace_line1+'\n')
   with open(Config.rank_id_temp_path, "r") as f:
        for line in f:   
            line = line.strip(',\n')
            items = tuple(line.split(','))
            msgs = data.setdefault(items[DPAIR], [OrderedDict({}) for msg in items[MSG]])
            for idx, msg in enumerate(msgs):
                msg.setdefault(items[MSG][idx], None)
   for tracecode, msgs in data.items():
       listStr = [str(tracecode).strip("(',')"),*['|'.join(msg.keys()) for msg in msgs]]
       trace_line = ','.join(listStr)
       outfile.write(trace_line+'\n')
   return 1

@app.route('/iot/display/<filename>')
def display(filename):
       if filename == "geo":
          res = pd.read_csv(Config.rank_geo_path)
          return render_template("index.html", name=filename, data=resa.to_html())
       elif filename == "id":
            if geotoid() == 1:
               if combine() == 1:
                  res = pd.read_csv(Config.rank_id_path)
                  return render_template("index.html", name=filename, data=res.to_html())
     
if __name__ == '__main__':    
     app.run(debug = True)
     
    