#include <iostream>
#include <sys/types.h>
#include <unistd.h>
#define _OE_SOCKETS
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
#include "vcd-writer/src/vcd_utils.cpp"
#include "vcd-writer/src/vcd_writer.cpp"
#include <boost/dynamic_bitset.hpp>

using ordered_json = nlohmann::ordered_json;
using namespace vcd;
using namespace utils;

void read_json(std::string adress,int& n_steps, int& pack_size,
     int& gr_len, int& timeout, std::vector<int> &sizes,
     std::vector<std::string> &order, std::string &timescale, int &step){
        using ordered_json = nlohmann::ordered_json;
        std::ifstream f(adress);
        auto data = nlohmann::ordered_json::parse(f);
        n_steps = data["n_steps"];
        pack_size =data["packet_size"];
        gr_len = data["group_length"];
        timeout = data["timeout"];
        std::string read_timescale = data["timescale"];
        std::string value;
        int pos = 0;
        int indic = 0;
        while(pos<read_timescale.size()){
            if(indic == 0){
                if((read_timescale[pos]) != ' '){
                    value = value+read_timescale[pos];
                }
            }
            if(indic == 1){
                timescale = timescale  + read_timescale[pos];
            }
            if((read_timescale[pos]) == ' '){
                indic = 1;
            }
            pos = pos+1;
        }
        step = std::stoi(value);
        ordered_json json_object = data["outputs"];
        int col = 0;
        for(auto it = json_object.begin(); it!=json_object.end(); ++it){
            order.push_back(it.key());
            sizes.push_back(it.value());
            col =  col + 1;
        }
    }


int main(int argc,char* argv[])
{
    std::vector<std::string> order;
    std::vector<int> sizes;
    std::string timescale;
    int n_steps, pack_size, gr_len, step, time_out;
    int index = 0;   //index of moment of time
    std::string adress =  argv[5];
    int sending_port = strtol(argv[4], NULL,10);
    int listen_port = strtol(argv[3], NULL, 10);
    int number_of_packets = strtol(argv[6],NULL,10);
    std::string filename =argv[7];
    read_json(adress, n_steps, pack_size, gr_len, time_out, sizes, order, timescale, step);
    std::size_t const size_in_bits =pack_size*8 +32;
    vcd::HeadPtr head;
    if(timescale == "ns"){
        head  = vcd::makeVCDHeader(TimeScale::ONE, TimeScaleUnit::ns,utils::now());
    }
    else if(timescale == "s"){
        head  = vcd::makeVCDHeader(TimeScale::ONE, TimeScaleUnit::s,utils::now());
    }
    else if(timescale == "ms"){
        head  = vcd::makeVCDHeader(TimeScale::ONE, TimeScaleUnit::ms,utils::now());
    }
    else if(timescale == "us"){
        head  = vcd::makeVCDHeader(TimeScale::ONE, TimeScaleUnit::us,utils::now());
    }
    else if(timescale == "ps"){
        head  = vcd::makeVCDHeader(TimeScale::ONE, TimeScaleUnit::ps,utils::now());
    }
    else if(timescale == "fs"){
        head  = vcd::makeVCDHeader(TimeScale::ONE, TimeScaleUnit::fs,utils::now());
    }
    std::map<std::string, VarPtr> signals;
    VCDWriter writer(filename, head);
    std::string cellname = "counter";
    std::string f;
    std::string ip_adress =argv[2];  //"172.16.5.203";//argv[2];//"172.16.5.203";//argv[2];
    int overall_len = 0;
    for (auto &it : sizes){
       overall_len = overall_len + it;
    }
    int size_of_pack = 32;
    uint8_t suc_mes[4] = {0x4F,0x4B,0x69,0x00};
    uint8_t fail_mes[4] = {0x42,0x61,0x64,0x00};
    int client_socket = socket(AF_INET, SOCK_DGRAM, 0);
    if (client_socket == -1){
        std::cerr << "Cant create socket";
        return -1;
    }
    int listening = socket(AF_INET, SOCK_DGRAM, 0);
    if (listening == -1){
        std::cerr << "Cant create socket";
        return -1;
    }
    struct sockaddr_in client;
    socklen_t clientSize = sizeof(client);
    client.sin_family = AF_INET;
    client.sin_port = htons(sending_port);
    inet_pton(AF_INET, ip_adress.c_str(), &client.sin_addr);
    sockaddr_in hint;
    hint.sin_family = AF_INET;
    hint.sin_port = htons(listen_port);
    inet_pton(AF_INET, ip_adress.c_str(), &hint.sin_addr);
    if (bind(listening, (struct sockaddr *)&hint, sizeof(hint)) == -1)
    {
        std::cerr << "Cant bind to IP/port";
        return -2;
    }
    int recv_num =0;
    uint16_t prev_pack_num = -1;
    uint16_t group_start_num = -1;
    uint16_t cur_pack_num;
    int i = 0;
    u_int8_t* buf[gr_len] {nullptr};
    while(i<gr_len){
        buf[i] = new u_int8_t[size_in_bits/8];
        i = i+1;
    }
    while(recv_num <number_of_packets){
        i = 0;
        struct timeval timeout;
        timeout.tv_sec = 5;
        timeout.tv_usec = 0;
        setsockopt(listening,SOL_SOCKET,SO_RCVTIMEO,&timeout, sizeof(timeout));
        i = 0;
        int time_finish_recv = std::time(nullptr) +time_out;
        while(i<gr_len){
            if((recv_num ==0) && (i==1)){ //first package is not included to timeout
                time_finish_recv = std::time(nullptr) +time_out;
            }
            timeout.tv_sec = time_finish_recv - std::time(nullptr);
            ssize_t data;
            if(timeout.tv_sec<=0){
                data = -1;
            }
            else{
                setsockopt(listening,SOL_SOCKET,SO_RCVTIMEO,&timeout, sizeof(timeout));
                data = recvfrom(listening, buf[i], size_in_bits/8, 0, (sockaddr *)&client, &clientSize);
            }
            if(data == -1) {
                if(((recv_num==0) && (i!=0)) || (recv_num!=0)){
                    int u = sendto(client_socket,&fail_mes, size_of_pack,0, (struct sockaddr *)&client, sizeof(client));
                }
                prev_pack_num = group_start_num;
                time_finish_recv = std::time(nullptr) +time_out;
                i = 0;
                continue;
            }
            int j = 0;
            std::string num_str;
            int k = 0;
            u_int8_t num_start= *(buf[i]);
            u_int8_t num_finish = *(buf[i]+1);
            cur_pack_num =num_start + num_finish*256;
            if((uint16_t)(prev_pack_num + 1) != cur_pack_num) {
                ssize_t data = 2;
                while(data!=-1){
                    setsockopt(listening,SOL_SOCKET,SO_RCVTIMEO,&timeout, sizeof(timeout));
                    data = recvfrom(listening, buf[i], size_in_bits/8, 0, (sockaddr *)&client, &clientSize);
                }
                int u = sendto(client_socket,&fail_mes, size_of_pack,0, (struct sockaddr *)&client, sizeof(client));
                prev_pack_num = group_start_num;
                time_finish_recv = std::time(nullptr) +time_out;
                i = 0;
                continue;
            }
            prev_pack_num = prev_pack_num+1;
            i = i+1;
        }
        i = 0;
        while (i < gr_len){
            int j = 0;
            int position = pack_size*8-1;
            int counter = 0;
            int cur_position = 0;
            std::string name;
            u_int8_t par;
            int pos;
            counter = 0;
            std::string f;
            while(counter<order.size()){
                f.clear();
                int y = 0;
                int pos;
                while (y < sizes[counter]){
                    int num_pack = (cur_position/8) +4;
                    int pos = (cur_position%8);
                    u_int8_t one =1;
                    par = *(buf[i]+num_pack);
                    int bit = (par >> pos) & one;
                    if(bit == 0){
                       f = "0" +f;
                    }
                    if(bit == 1){
                       f = "1" +f;
                    }
                    cur_position = cur_position +1;
                    y = y + 1;
                }
                if(index == 0){
                    signals[order[counter]] = writer.register_var(cellname, order[counter], VariableType::wire, sizes[counter],f,false);
                }
                if(index>0){
                    writer.change(signals[order[counter]], index, f);
                }
                counter = counter +1;
            }
            index = index + 1*step;
            i = i + 1;
        }
        int u = sendto(client_socket,&suc_mes, sizeof(suc_mes),0, (struct sockaddr*) &client, sizeof(client));
        i = 0;
        int counter= 0;
        group_start_num = group_start_num +gr_len;
        recv_num = recv_num + gr_len;
        if(number_of_packets - recv_num <gr_len){
           gr_len = number_of_packets - recv_num;
        }
    }
    i = 0;
    while(i <gr_len){
        delete buf[i];
        i = i +1;
    }
    return 0;
}
