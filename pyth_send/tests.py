import os
from comparator import comparator, make_json
from comparator_c import comparator_c
from generate_vcd import make_vcd
def test1(n_packets,percent, group_length,timeout, my_port_get, my_port_send):
    ip_adress = "172.16.5.203"
   # my_port_get = 1251
   # my_port_send = 1252
    vcd = "test1/generated.vcd"
    file_adress ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test1/file.vcd" #"test1/file.vcd"
    json_file ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test1/generated.json"#"test1/generated.json" #"test1/generated.json"
    make_json("test1/generated.json", "test1/file_or.vcd", group_length,timeout)
    make_vcd("test1/generated.json", "test1/generated.vcd", n_packets)
    path_to_a_out = "/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/c++_recv/a.out"#"/home/sguzik/c++_my/a.out"
    
    main_str = 'python3' + " " + "vcd_udp.py" + " "  +ip_adress+" " + " "+str(my_port_get)+" " +str(my_port_send)+" " +str(json_file)+" "+str(n_packets) + " " +str(file_adress) + " " + str(vcd) + " "+str(percent) + " " + str(path_to_a_out)
    proc = os.system(main_str)
    result = comparator_c("test1/file.vcd","test1/generated.vcd", n_packets)
    if(result):
        print("test1 passed ", "n_packets = ", n_packets, ", percent = ", percent, "group_length = ", group_length, "timeout= ", timeout)
    else:
        print("test1 failed ", "n_packets = ", n_packets, ", percent = ", percent, "group_length = ", group_length, "timeout= ", timeout)

    return result #comparator("test1/file.vcd","test1/generated.vcd", n_packets)


def test2(n_packets,percent, group_length,timeout, my_port_get, my_port_send):
    ip_adress = "172.16.5.203"
    #my_port_get = 1349
    #my_port_send = 1258
    json_file ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test2/file.json" #"test1/generated.json"
    original_vcd = "test2/counter.vcd"
    vcd = "test2/generated.vcd"
    file_adress = "/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test2/file.vcd"
    path_to_a_out = "/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/c++_recv/a.out"#"/home/sguzik/c++_my/a.out"
    make_json(json_file, original_vcd, group_length,timeout)
    make_vcd(json_file, vcd, n_packets)
    main_str = 'python3' + " " + "vcd_udp.py" + " "  +ip_adress+" " + " "+str(my_port_get)+" " +str(my_port_send)+" " +str(json_file)+" "+str(n_packets) + " " +str(file_adress) + " " + str(vcd) + " "+str(percent) + " " + str(path_to_a_out)
    proc = os.system(main_str)
    result = comparator_c(vcd,file_adress, n_packets)
    if(result):
        print("test2 passed ", "n_packets = ", n_packets, ", percent = ", percent, "group_length = ", group_length, "timeout= ", timeout)
    else:
        print("test2 failed ", "n_packets = ", n_packets, ", percent = ", percent, "group_length = ", group_length, "timeout= ", timeout)
    return result #comparator(vcd,file_adress, n_packets)


def test3(n_packets,percent,group_length, timeout, my_port_get, my_port_send):
    ip_adress = "172.16.5.203"
    #my_port_get = 1349
    #my_port_send = 1258
    path_to_a_out = "/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/c++_recv/a.out"#"/home/sguzik/c++_my/a.out"
    json_file ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test3/file.json"
    original_vcd = "test3/sha256.vcd"
    vcd = "test3/generated.vcd"
    file_adress = "/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test3/file.vcd"
    make_json(json_file, original_vcd,group_length, timeout)
    make_vcd(json_file, vcd, n_packets)
    main_str = 'python3' + " " + "vcd_udp.py" + " "  +ip_adress+" " + " "+str(my_port_get)+" " +str(my_port_send)+" " +str(json_file)+" "+str(n_packets) + " " +str(file_adress) + " " + str(vcd) + " "+str(percent) + " " + str(path_to_a_out)
    proc = os.system(main_str)
    result = comparator_c(vcd,file_adress, n_packets)
    if(result):
        print("test3 passed ", "n_packets = ", n_packets, ", percent = ", percent, "group_length = ", group_length, "timeout= ", timeout)
    else:
        print("test3 failed ", "n_packets = ", n_packets, ", percent = ", percent, "group_length = ", group_length, "timeout= ", timeout)
    return result #comparator_c(vcd,file_adress, n_packets)