import sys
sys.path.append("..")
from config import *
import pandas as pd
import numpy as np

if __name__ == '__main__':
    f = open(Config.rank_geo_path, "r") 
    outfile = open(Config.rank_id_path, "w")
    for line in f:
      trace_list = line.split(",")
      trace_code = (trace_list)[0]
      ep_t_1 = (trace_list)[1]
      ep_t_2 = (trace_list)[2]
      ep_t_3 = (trace_list)[3]
      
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
                   print(trace_line)
                   f_location = open(Config.location_path, "r")   
                   f2 = f_location.readlines()
                   for line in f2:
                       trace_list = line.split(",")
                       ep_id = (trace_list)[0]
                       geohascode = (trace_list)[3]
                       if geohascode.strip('\n') == ep_t_2:
                          listStr1 = [trace_line, ep_id, ep_t_3]
                          trace_line1 = ','.join(listStr1)
                          print(trace_line1)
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
                   print("trace_line",trace_line)
                  
                   f_location = open(Config.location_path, "r")   
                   f2 = f_location.readlines()
                   for line in f2:
                       trace_list = line.split(",")
                       ep_id = (trace_list)[0]
                       geohascode = (trace_list)[3]
                       if geohascode.strip('\n') == ep_t_2:
                          listStr1 = [trace_line, ep_id]
                          trace_line1 = ','.join(listStr1)
                          print("trace_line1",trace_line1)
                         
                          f_location = open(Config.location_path, "r")   
                          f2 = f_location.readlines()
                          for line in f2:
                              trace_list = line.split(",")
                              ep_id = (trace_list)[0]
                              geohascode = (trace_list)[3]
                              if geohascode.strip('\n')==ep_t_3.strip('\n'):
                                listStr2 = [trace_line1, ep_id]
                                trace_line2 = ','.join(listStr2)
                                print("trace_line2",trace_line2)
                                outfile.write(trace_line2+"\n")
    outfile.close() 
    print("Finshing geohashcode convert to userid...")       
  