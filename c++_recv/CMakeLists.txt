cmake_minimum_required(VERSION 3.18.4)
project(receiver_library)
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -std=c++1y -Wall")
set(CMAKE_PREFIX_PATH "./json")
file(GLOB   
           CPP_SOURCES ".cpp")
set(SOURCES library.cpp)
set(HEADERS library.h)
#add_executable(${PROJECT_NAME} ${CPP_SOURCES})
add_executable(${PROJECT_NAME} ${SOURCES} ${HEADERS})
#add_library(RECEIVER SHARED ${SOURCES} ${HEADERS})
set(VCD_SOURCES vcd-writer/src/vcd_utils.cpp vcd-writer/src/vcd_writer.cpp)
set(VCD_HEADERS vcd-writer/include/vcd_writer.h)
add_library(VCD SHARED ${VCD_SOURCES} ${VCD_HEADERS})

set(VCD_LIB_DIR vcd_writer/build/libvcdwriter.so)

#find_library(VCD_LIB_DIR vcd)
find_package(nlohmann_json 3.2.0 REQUIRED)
#target_link_libraries(receiver_library PRIVATE nlohmann_json::nlohmann_json)
#target_link_libraries(receiver_library PRIVATE VCD)
target_link_libraries(receiver_library PRIVATE VCD)


#target_link_libraries(VCD_LIB_DIR PRIVATE nlohmann_json::nlohmann_json)
