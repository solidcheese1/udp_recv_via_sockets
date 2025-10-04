#pragma once
#include <iostream>
#include <sys/types.h>
#include <unistd.h>
#include <sys/socket.h>
#include <netdb.h>
#include <arpa/inet.h>
#include <string.h>
#include <string>
#include <algorithm>
#include <fstream>
#include <unordered_map>
#include <map>
#include <bitset>
#include <vector>
#include <fstream>
#include <ctime>
#include <stdlib.h>
#include <string_view>

#include "json/single_include/nlohmann/json.hpp"
#include "vcd-writer/include/vcd_writer.h"
#include <boost/dynamic_bitset.hpp>

class Receiver{
    private:
        std::string ip_adress_get;
        std::string ip_adress_send;
        int listen_port;
        int sending_port;
        int client_socket;
        int listening;
        // Bind socket
        sockaddr_in client;
        sockaddr_in hint;

        void read_json(std::string adress,int& n_steps, int& pack_size, 
        int& gr_len, int& timeout, std::vector<int> &sizes,                //std::map<std::string,int> &outputs, 
        std::vector<std::string> &order, std::string &timescale, int &step);
    public:
        Receiver(std::string ip_adress_get,std::string ip_adress_send,int listen_port, int sending_port);
        void start_recv_process(std::string adress, int number_of_packets, std::string filename);
};