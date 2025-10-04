from send_test import generate_package
import random
import numpy as np

def read_json(file_json):    
    import json
    outputs={}
    with open(file_json, 'r', encoding = 'utf-8') as f:   
        text = json.load(f)
    units = text["timescale"]    
    packet_size = text["packet_size"]
    group_length  = text["group_length"]
    timeout = text["timeout"]
    for el in text["outputs"]:
        outputs[el] = text["outputs"][el]

    return outputs, packet_size, units, group_length, timeout


def send_test(n_packets,ip_adress, my_port_get,json_file,my_port_send,vcd,percent):
    #succ_pack = b'\0x4F\0x4B\0x69\0x00'
    succ_pack = b'OKi\x00'
    #fail_pack = b'\0x42\0x61\0x64\0x00'
                #b'Bad\x00OKi\x00\x10\xef\xf2\x80\xff\x7f\x00\x00\x0c\x00\x00\x00\x00\x00\x00\x00172.16.5'
    fail_pack = b'Bad\x00OKi\x00\xb0\x8e\xa6\x15\xfc\x7f\x00\x00\x0c\x00\x00\x00\x00\x00\x00\x00172.16.5'
    fail_pack = b'Bad'
    size_of_res = 32 #size of suck and fail packs
    n_to_loose = round(n_packets*percent/100)
    numbers = set([])
    while(len(numbers)<n_to_loose):
       k = random.randint(0,n_packets)
       numbers.add(k)
 
    import socket
    outputs, packet_size, units, group_length, timeout = read_json(json_file)
    indic = 0 #для намеренного создания ошики
                                                                      
    client = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)  
    client.bind((ip_adress, my_port_send))
    packages = generate_package(json_file, vcd,n_packets) 
    overall_size = 0
    for el in outputs:
        overall_size = overall_size +outputs[el] 
   
                
    outputs_rev = dict(reversed(outputs.items()))
    counter = 0 #счетчик внутри групп
    group_start = 0
    k = 0
    indic = 0
    while(k<n_packets):
        
        if k in numbers:
            numbers.remove(k)
            k = k +1
            if(k== n_packets):
                k = k-1
       
        if(counter<group_length):
           message = packages[k]
           client.sendto(message,(ip_adress,my_port_get))
           k =k+1
           counter = counter+ 1
        else:
            counter =0
            data = b""
            while((data!=succ_pack) and (data[:3]!= fail_pack)):
               data, adress = client.recvfrom(size_of_res) #получеие подтвердения или ошики 32!!
               #print("recved", data)
               
            if(data == succ_pack):
                group_start = group_start+group_length
                if(n_packets-group_start<group_length):
                    group_length = n_packets-group_start
            else:
                
                k = group_start
                counter = 0
        if(k == n_packets):
            data =""
            while(data!=succ_pack) and (data[:3]!=fail_pack):   
                 data, adress = client.recvfrom(size_of_res) #получеие подтвердения или ошики
                 #print("recved",data)
                  
            
            if(data == succ_pack):
                break
            else:
               
                k = group_start
                counter = 0




