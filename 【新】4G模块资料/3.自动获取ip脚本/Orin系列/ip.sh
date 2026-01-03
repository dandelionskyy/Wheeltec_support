#!/bin/bash
##检测IP连通性，若不通则进行拨号

PIP="www.baidu.com"

while true ;
do
echo "正在检测IP是否连通"
/bin/ping $PIP -c 3 >/dev/null 2>&1
if [ "$?" != "0" ]; then 
echo "dongguan"|sudo -S  dhclient -v usb0
fi
echo "正在检测IP是否连通"
/bin/ping $PIP -c 3 >/dev/null 2>&1
if [ "$?" != "0" ]; then  
echo "dongguan"|sudo -S dhclient -v usb1
fi 
sleep 20
done

