#!/usr/bin/env python
# -*- coding:UTF-8 -*-
from __future__ import print_function
import socket

# 定义一个函数来解析数据包
def parse_data(data,len):
    start_angle = (data[4]*256+data[5])/100.0  # 计算起始角度
    speed = 2500000/(data[6]*256+data[7]) # 计算转速
    distances = []  # 初始化距离列表

    # 遍历数据包中的距离数据
    for x in range(8, len-12, 2):
        if data[x] & 0x80:
            distance = (data[x] & 0x7F)*256+data[x+1]  # 计算距离
        else:
            distance = data[x] * 256 + data[x + 1]
#  打印某个角度范围的距离：
      #   if start_angle<280 and start_angle>260:
      #       print(distance)
        distances.append(distance)  # 添加到列表
    return speed, start_angle, distances

# 定义一个函数来打印数据包的内容
def print_data(speed, start_angle, distances,last_angle):
    if last_angle - start_angle > 100:
        print("*******************************")

    # 打印转速、起始角度和数据点
    print("转速:", speed, end="\t")
    print("起始角度:", start_angle, end="\t")
    print("数据【距离（mm）】：", end="\t")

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
        # 连接到雷达
        # client_socket.connect((radar_ip, radar_port))
        print("已连接到雷达:", radar_ip, ":", radar_port)

        # 循环读取数据    
        while True:
            try:
                data , addr = client_socket.recvfrom(160)  # 读取1个字节的数据
                if data[0] == 0xA5:
                    if data[1] == 0x5A:
                        if data[2] == 0x00:
                            list_len = data[3]  # 获取一帧总字节长度
                            # 解析和打印数据包
                            speed, start_angle, distances = parse_data(data, list_len)
                            print_data(speed, start_angle, distances, last_angle)
                            last_angle = start_angle  # 更新上一个角度
            except Exception as e:
                pass  # 忽略异常
    except Exception as e:
        pass  # 忽略异常

