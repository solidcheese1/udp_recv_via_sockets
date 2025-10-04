from multiprocessing import Process, Queue
import socket
from vcd.writer import VCDWriter
from sys import argv
import os
from copy import deepcopy
from sending_with_loosing import send_test 
import time
import re
from send_test import send_times
from correction_recv import recv_corr

def read_json(file_json):    
    import json
    outputs={}
    with open(file_json, 'r', encoding = 'utf-8') as f:   
        text = json.load(f)
    units = text["timescale"]    
    packet_size = text["packet_size"]
    group_length  = text["group_length"]
    timeout = text["timeout"]
    cl_timeout = text["cleaning_timeout"]
    for el in text["outputs"]:
        outputs[el] = text["outputs"][el]

    return outputs, packet_size, units, group_length, timeout, cl_timeout



def pr2(path_to_a_out,ip_adress, my_port_get, my_port_send, json_file, n_packets, file_adress,vcd, percent):
    

    main_str = f"{path_to_a_out} {10} {ip_adress} {str(my_port_get)} {str(my_port_send)} " \
           f"{str(json_file)} {str(n_packets)} {str(file_adress)}  {str(vcd)} {str(percent)}"

    proc = os.system(main_str) #execution





def main(ip_adress, my_port_get, my_port_send, json_file, n_packets, file_adress,vcd, percent, path_to_a_out):
    
    server_get = socket.socket(socket.AF_INET,socket.SOCK_DGRAM) 
    cell_name ="counter"
    p1 = Process(target= send_test, args = (n_packets,ip_adress, my_port_get,json_file,my_port_send,vcd,percent,))
    #p2 = Process(target=recv_corr,args = (server_get, file_adress, cell_name,json_file,n_packets, my_port_send, ip_adress, ))
   # p2 = Process(target=pr2,args = (path_to_a_out,ip_adress, my_port_get, my_port_send, json_file, n_packets, file_adress,vcd, percent, ))
   # p2.start()
    p1.start()
    
    
pyscript,ip_adress, my_port_get,my_port_send, json_file, n_packets, file_adress, vcd, percent, path_to_a_out = argv
main(argv[1], int(argv[2]),int((argv[3])),(argv[4]),int(argv[5]), argv[6], argv[7], int(argv[8]), argv[9])