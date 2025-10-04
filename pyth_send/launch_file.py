import os
from comparator import make_json
from comparator_c import comparator_c
from generate_vcd import make_vcd
import tests
#make_json("test1/generated.json", "test2/counter.vcd",20,2) #empty json file adress, vcd file adress, group_length, timeout
#make_vcd("test3/file.json", "test3/generated.vcd", 300)#json file adress, empty vcd file adress, n_packets
ip_adress = "172.16.5.203"
my_port_get = 1349
my_port_send = 1258
path_to_a_out ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/c++_recv/a.out" #"/home/sguzik/c++_my/a.out"
vcd = "/opt/exchange/tests_for_vcd_recv/test1/generated.vcd" # adress of sent vcd file
n_packets = 20
percent = 0
file_adress ="/opt/exchange/tests_for_vcd_recv/test1/file.vcd"
json_file ="/opt/exchange/tests_for_vcd_recv/test1/generated.json"
#file_adress = "/home/sguzik/c++_my/file.vcd"

main_str = f"python3 vcd_udp.py {ip_adress} {str(my_port_get)} {str(my_port_send)} " \
           f"{str(json_file)} {str(n_packets)} {str(file_adress)}  {str(vcd)} {str(percent)} {str(path_to_a_out)}"

#print(comparator_c(file_adress, vcd,199))


proc = os.system(main_str) #execution
#print(comparator_c(file_adress, vcd,599))

#tests.test1(200,0, 60,2,my_port_get,my_port_send)
#print('\n')
#tests.test2(400,20, 30,2, my_port_get, my_port_send)
#print('\n')
#tests.test2(600,20,255,2, my_port_get, my_port_send)
#print('\n')
#tests.test1(100,20, 10,2, my_port_get, my_port_send)


#tests.test4(1,0,2,my_port_get, my_port_send)
#print('\n')
#tests.test1(400,20, 255,2)
#print('\n')
#tests.test1(100,20, 10,2)
#print('\n')
#tests.test2(600,20,255,2)
#print('\n')
#tests.test2(600,5,100,2)
#print('\n')
#tests.test3(200,20,50,2,my_port_get, my_port_send)

#print(comparator_c(vcd, file_adress,9))
#for execution of tests2 and 1 it is nessesary 
#to change var size_in_bits = 8*pack_size+32
#tests.test3(100,20,5,3)
#tests.test3(100,1,25,10)



