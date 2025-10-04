from multiprocessing import Process, Queue
import socket
from vcd.writer import VCDWriter
from sys import argv
import os
from copy import deepcopy
import time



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


def send_times(n_packets,ip_adress, my_port_get,json_file,my_port_send,vcd):
    import socket
    outputs, packet_size, units, group_length, timeout = read_json(json_file)
    indic = 0 #для намеренного создания ошики

    #json_file = "test/counters.json"
    #vcd = "test3/generated.vcd" #"file.vcd"#"test1/generated.vcd"
    client = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)  
    client.bind((ip_adress, my_port_send))
    packages = generate_package(json_file, vcd,n_packets)  
    message = packages[0]
    counter = 0 #счетчик внутри групп
    group_start = 0
    k = 0
    
    while(k<n_packets):
        print("I am here")
        #if k == 3 and indic == 0:
           # k = k+4
          #  indic = indic +1
       # if k == 15 and indic == 1:
            #k = k+1
           # indic = indic+1
       # if k == 20 and indic ==2:
          # k = k-1
          # indic = indic +1
        if(counter<group_length):
           message = packages[k]
           print(message)
           client.sendto(message,(ip_adress,my_port_get))
           k =k+1
           counter = counter+ 1
        else:
            counter =0
            data, adress = client.recvfrom(1) #получеие подтвердения или ошики
            int_val =int.from_bytes(data,"little")
            print("sending_function recved answer", int_val)
            #print(int_val)
            if(int_val == 1):
                group_start = group_start+group_length
            else:
                #print("error")
                #print(group_start)
                k = group_start



def generate_package(json_file, vcd_file, numb_of_packets): # numb - номер пакета
    import io
    from vcd.reader import TokenKind, tokenize
    outputs, packet_size, units, group_length, timeout = read_json(json_file)
    size_of_packet = packet_size #!!!!!!!!!
    times = [None]*(numb_of_packets) #array of "signals"
    signals ={} #signals at the moment of time
    vcd =open(vcd_file, "rb")
    tokens = tokenize(io.BytesIO(vcd.read()))
    token = next(tokens)
    id_codes = {}
    packages_to_send = []
    while((token.kind != TokenKind.CHANGE_TIME)):#TokenKind.DUMPVARS
        if token.kind is TokenKind.VAR:
            id_codes[token.data.id_code] =(token.data.reference) #cell+pin_name


        token = next(tokens)
    for el in id_codes:
        signals[el] = 'x'
   
    token = next(tokens)
    token = next(tokens)
    times[0] = deepcopy(signals)
    n_send_packets = 0
    while(n_send_packets<numb_of_packets):
        if(token.kind == TokenKind.CHANGE_TIME): 
            
            n_send_packets = n_send_packets +1
            if(n_send_packets>=numb_of_packets):
                break
            
            times[n_send_packets] = deepcopy(times[n_send_packets-1])
        else:
            if(token.kind == TokenKind.CHANGE_SCALAR) or (token.kind == TokenKind.CHANGE_VECTOR):
               name = id_codes[token.data.id_code]
               siz = outputs[name]
               times[n_send_packets][token.data.id_code] = int(token.data.value)

           
        try:  
           token = next(tokens)
        except StopIteration:
            break
    n = 0 # number of current packet
    while(n<numb_of_packets):#len(times)):
        el = times[n]
        if(el == None):
            print("None", n)
        byt_num = bin(n)[2:].zfill(16) #number of cur packet - 2 bytes
        zero  = 0
        byt0 = bin(zero)[2:].zfill(16)#reserved bytes
        pack_cur = ""   #current packet(little endian)
        pack_cur = str(byt_num) +pack_cur
        pack_cur = str(byt0) + pack_cur 
        size = 0 #sum size of all signals
        for sig in el:
            size = outputs[id_codes[sig]]
            cur_sig = bin(el[sig])[2:].zfill(size)
            pack_cur = str(bin(el[sig])[2:].zfill(size)) + pack_cur
            
        
        
        int_pack_cur = int(pack_cur,2)
        all_bits = ""
        try:
           all_bits =""
           sense_bytes = int_pack_cur.to_bytes(size_of_packet+4,'little') #32
           all_bits = pack_cur
        except OverflowError:
            break
        
       # byt_num = bin(n)[2:].zfill(16) #number of cur packet - 2 bytes
       # print("byt_num")
      #  print(byt_num)
       # zero  = 0
       # byt0 = bin(zero)[2:].zfill(16)#reserved bytes
       # all_bits = all_bits +str(byt0) +str(byt_num)
       # rev_bytes = int(byt0).to_bytes(2,"little")
       # numb_bytes = int(byt_num).to_bytes(2, "little")
        send_package  = sense_bytes
        #send_package = int(all_bits,2).to_bytes(8,"little")
        #send_package = sense_bytes + rev_bytes + numb_bytes
        #send_package = numb_bytes +rev_bytes +sense_bytes
        
        
        packages_to_send.append(send_package)

        n = n + 1
    
    return (packages_to_send)