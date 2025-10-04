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
    units = list(filter(None,re.split (r'(\d+)', units)))

    return outputs, packet_size, units, group_length, timeout, cl_timeout

def cleaning_socket_buffer(server_get, size_of_packet, cl_timeout):
    while True:
      try:
         server_get.settimeout(cl_timeout)
         data = server_get.recv((size_of_packet+16+16))
         info_bytes = data[-32:]
         numb_bytes = info_bytes[-16:]
         p_numb_new =str(int.from_bytes(numb_bytes,"little"))
         p_numb_new = int(p_numb_new,2)
         
      except socket.timeout:
          break
      


def recv_corr(server_get, file_adress, cell_name,json_file, n_packets, my_port_send, ip_adress):  
    outputs, packet_size, units, group_length, timeout, cl_timeout = read_json(json_file) 
    succ_pack = b'\0x4F\0x4B\0x69\0x00'
    fail_pack = b'\0x42\0x61\0x64\0x00'
    if (int(units[0]!=1) and (int(units[0])%10!=0)):
        step = int(units[0])
        units = "1 " +str(units[1])
        units.encode("utf-8")
    else:
        units = str(units[0]) + str(units[1])
        step = 1
        
    size_of_packet = packet_size*8
    open(file_adress, "w").close() #стереть содеримое
    vcdFile = open(file_adress, "w")
    counter_beg = -1 #первв пакет, котор оидается номер 0 (0-(-1)) = 1

    overall_size = 0 #cуммарн размер всех сигналов
    p_numb = -1
    indic = 0 #нуно зарегистрировать переменне
    conditions = {}
    for el in outputs:
        overall_size = overall_size+outputs[el]
    outputs_rev = dict(reversed(outputs.items()))
    with VCDWriter(vcdFile, timescale=units, date='today',check_values = False) as writer:
            signals = {}
            writer._set_timestamp(0)
            times = []
            conditions = {}

            i = 0
            time_finish = time.time() +timeout
            while((i<n_packets) or (n_packets == 0)):
                 
                conditions = {}
                try:
                    server_get.settimeout(time_finish- time.time())
                    datas,adress = server_get.recvfrom(size_of_packet+16+16)
                    
                except (socket.timeout) or (socket.error):

                    cleaning_socket_buffer(server_get, size_of_packet, cl_timeout)
                    server_get.sendto(fail_pack, (ip_adress,my_port_send))
                    times = []
                    i = counter_beg+1
                    time_finish = time.time() +timeout
                    continue

                info_bytes = datas[-32:]
                numb_bytes = info_bytes[-16:]
                p_numb_new =str(int.from_bytes(numb_bytes,"little"))
                p_numb_new = int(p_numb_new,2)


                if(p_numb_new - p_numb!= 1):
                    cleaning_socket_buffer(server_get, size_of_packet, cl_timeout)
                    server_get.sendto(fail_pack, (ip_adress,my_port_send))
                    p_numb = counter_beg
                    time_finish = time.time() + timeout
                    i = counter_beg+1
                    times = []

                    counter = 0
                else:
                    
                    p_numb = p_numb_new
                    datas =datas[:-32] # without info bytes
                    int_val =int.from_bytes(datas,"little")
                    datas = bin(int_val)[2:].zfill(overall_size)
                    
                    outputs_rev = dict(reversed(outputs.items()))
                    c = 0
                    for el in outputs_rev:
                        k = outputs_rev[el]
                        conditions[el] =datas[:k]
                        datas = datas[k:]
                    c = 0
               
                       
            
                    times.append(conditions)


                    if(len(times) == group_length):
                        
                        
                        server_get.sendto(succ_pack, (ip_adress,my_port_send))
                        counter = 0
                        time_finish = time.time() +timeout
                        s = 0
                        pr_ind = 0
                        if(indic == 0):
                            for el in outputs:
                             
                              signals[el] = writer.register_var(cell_name,el,'wire', size = outputs[el],init = times[0][el])                       
                            indic = 1
                            s = 1
    
    
                        while(s<group_length): 
                            
                            for el in signals:
                                writer.change(signals[el],(counter_beg+1+s)*step, (times[s][el]))
                            s = s+1
    
                        times = []
                        counter_beg = counter_beg+group_length
                        writer.flush()
                        if(n_packets - (counter_beg+1)<group_length):
                            group_length = n_packets - (counter_beg+1)
                        time_finish = time.time() + timeout
    
                    i = i+1


