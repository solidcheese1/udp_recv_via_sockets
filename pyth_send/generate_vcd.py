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

def make_vcd(json_file,file_adress, n_timesteps):
    import random
    from vcd.writer import VCDWriter
    outputs, packet_size, units, group_length, timeout, cl_timeout = read_json(json_file)
    open(file_adress, "w").close() #стереть содеримое
    vcdFile = open(file_adress, "w")
    conditions = {}
    cell_name ="counter"
    times = []
    g = 0
    while(g<n_timesteps):
      conditions= {} 
      for el in outputs:
         l = outputs[el] #длина сигнала
         i = 0
         s =""
         while(i<l):
            s = s+str(random.randint(0,1))
            i = i+1
     
         conditions[el] = s

      times.append(conditions)
      g = g+1

            


    with VCDWriter(vcdFile, timescale=units, date='today',check_values = False) as writer:
        signals = {}
        writer._set_timestamp(0)
        conditions = times[0]
        for el in outputs:
            
            signals[el] = writer.register_var(cell_name,el,'wire', size = outputs[el],init = conditions[el])
        
        i = 1
        step = 1
        while(i<n_timesteps):
             for el in outputs:
                writer.change(signals[el],(i)*step, (times[i][el]))
             i = i+1
