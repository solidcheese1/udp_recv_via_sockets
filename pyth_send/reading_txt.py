from vcd.writer import VCDWriter
from sys import argv
import os
import copy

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

def main(json_file, n_packets, txt_adress, vcd_adress):
    #json_file = "/home/sguzik/git_modified_correcting/udp2vcd/test3/file.json"
    outputs, packet_size, units, group_length, timeout = read_json(json_file)
    units = units.split()
    print(units[0])
    print(units[1])
    if (int(units[0]!=1) and (int(units[0])%10!=0)):
        step = int(units[0])
        units = "1 " +str(units[1])
        units.encode("utf-8")
    else:
        units = str(units[0]) + str(units[1])
        step = 1
    moments = []
    signals = {}
    moment = {}
    times = []

    n_steps = n_packets #число моментов времени
    adress = txt_adress  #"/home/sguzik/c++_my/out.txt"
    VCDFile = vcd_adress #"file.vcd"
    cell_name = "counter"
    file_txt = open(adress,"r")
    file_data = file_txt.read()
    lines = file_data.splitlines()
    index = 0
    d =0
    while(d<n_steps):
        indic = 0
        for el in outputs:
            y = lines[index]
            if(y[0] == "#"):
               print(index)
               y = y[1:]
               times.append(int(y))
               index =index+1
               y = lines[index]
            moment[el] = y
            index = index +1
        moments.append(copy.deepcopy(moment))
        d = d+1
        # moment.clear()


    file_txt.close()
    

            

    index = 0   

    vcdFile = open(VCDFile, "w")         

    with VCDWriter(vcdFile, timescale=units, date='today',check_values = False) as writer:
         writer._set_timestamp(0)
         d =0
         while(d<n_steps):

            time = times[d]*10
            for el in outputs:
                if(time == 0):
                    signals[el] = writer.register_var(cell_name,el,'wire', size = outputs[el],init = moments[d][el])
                else:
                    writer.change(signals[el],time, moments[d][el])
            writer.flush()
            d = d+1

            
        
            
    
pyscript,json_file, n_packets, txt_adress, vcd_adress = argv
main(argv[1], int(argv[2]),(argv[3]),(argv[4]))


