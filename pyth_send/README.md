Для запуска из командной строки:

python3 vcd_udp.py {ip_adress} {my_port_get} {my_port_send} 
           {json_file} {n_packets} {file_adress}  {vcd} {percent}

Ip_adress-ip адрес
My_port_get- принимающий порт
My_port_send- отправляющий порт
json_file - адрес конфигурационного файла
n_packets- количество отправляемых пакетов
File_adress - адрес файла, для записи принятых пакетов
Vcd- адрес отправляемого vcd файла
Percent- процент специально потерянных во время отправки файлов

Параметры для запуска тестов из launch_file.py:
 test1(n_packets,percent, group_length,timeout)
(Количество пакетов, процент потерянных пакетов, длина группы, timeout)


Функция make_json(json_file_adress, vcd_file_adress, group_length, timeout)
json_file_adress- адрес заполняемого файла

Vcd_file_adress- адрес vcd файла, на основе которого нужно составить json файл

Group_length- длина группы
Timeout- таймаут


Функция make_vcd(json_file,file_adress, n_timesteps):
Json_file- адрес json файла, на основе которого составляется vcd файл
file_adress- адрес составляемого vcd файла
n_timesteps- число шагов по времени

Функция comparator(vcd_file1, vcd_file2, n_steps) 
Vcd_file1, vcd_file2- адреса сравниваемых vcd файлов
n_steps- число шагов по времени, по которым нужно сравнивать