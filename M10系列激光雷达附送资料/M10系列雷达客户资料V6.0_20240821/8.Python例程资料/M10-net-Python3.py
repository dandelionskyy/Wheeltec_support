#!/usr/bin/env python
# -*- coding:UTF-8 -*-
from __future__ import print_function
import socket

# 定义一个函数来解析数据包
def parse_data(data):
    start_angle = (data[2]*256+data[3])/100.0  # 计算起始角度
    speed = data[4] * 256 + data[5] # 计算转速
    distances = []  # 初始化距离列表

    # 遍历数据包中的距离数据
    for x in range(6, 87, 2):
        distance = data[x] * 256 + data[x + 1]  # 计算距离
        distances.append(distance)  # 添加到列表
    # 打印某个角度范围内的距离
    #   if  start_angle<100 and start_angle>80:
    #   print(distance)
    return speed, start_angle, distances

# 定义一个函数来打印数据包的内容
def print_data(speed, start_angle, distances,last_angle):
    if last_angle - start_angle > 100:
        print("*******************************")

    # 打印转速、起始角度和数据点
    print("转速:", speed, end="\t")
    print("起始角度:", start_angle, end="\t")
    print("数据【距离（mm）】*42个点：", end="\t")

    # 打印每个数据点的距离
    for distance in distances:
        print(distance, end="\t")
    print("\n")

# 主程序开始
if __name__ == '__main__':
    last_angle = 0  # 初始化上一个角度
    # 创建 socket 对象
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # 目标雷达的 IP 和端口
    radar_ip = "192.168.1.200"
    radar_port = 2369

    # 本地电脑的 IP 和端口
    local_ip = "192.168.1.102"
    local_port = 2368

    try:
        # 绑定本地地址
        client_socket.bind((local_ip, local_port))
        # client_socket.connect((radar_ip, radar_port))
        print("已连接到雷达:", radar_ip, ":", radar_port)
        # 循环读取数据
        while True:
            try:
                data , addr = client_socket.recvfrom(92)  # 读取1个字节的数据
                if data[0] == 0xA5:
                    if data[1] == 0x5A:    
                        # 解析和打印数据包
                        speed, start_angle, distances = parse_data(data)
                        print_data(speed, start_angle, distances, last_angle)
                        last_angle = start_angle  # 更新上一个角度
            except Exception as e:
                pass  # 忽略异常
    except Exception as e:
        pass  # 忽略异常
