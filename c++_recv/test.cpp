#include "library.cpp"

int main(){
   std::string ip_adress_get = "172.16.5.203";
   std::string ip_adress_send = "172.16.5.203";
   int listen_port =1349;
   int sending_port=1258;
   std::string filename ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test1/file.vcd";
   std::string adress ="/home/sguzik/git_modified_vcd/udp2vcd_copy/c_server_client/pyth_send/test1/file.json";
   int number_of_packets = 20;
   Receiver R(ip_adress_get,ip_adress_send,listen_port, sending_port);
    //creating_sockets(ip_adress_get,ip_adress_send, listen_port, sending_port, 
   R.start_recv_process(adress, number_of_packets, filename);
    
   std::cout << "end" << std::endl;
}