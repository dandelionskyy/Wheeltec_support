*****************************OpenNI上位机使用***************************************
支持相机：【Gemini、Astra S、Astra Pro、Astra Pro Plus、Dabai】
使用前创建设备规则
1.复制【56-orbbec-usb.rules】、【create_udev_rules】两个文件都同一个文件夹下
2.在该文件夹下打开终端，输入以下命令赋权限：
sudo chmod 777 56-orbbec-usb.rules
sudo chmod 777 create_udev_rules
3.在该文件夹下打开终端，输入以下命令创建设备规则
sudo ./create_udev_rules

Orbbec_Viewer for OpenNI使用
1.解压OrbbecViewer for OpenNI上位机安装包
2.进入解压后文件夹，双击【Orbbec_Viewer】或打开终端运行./Orbbec_Viewer来开启上位机
3.ir、深度、rgb、点云都能看到

OpenNI使用
1.解压OpenNI上位机安装包
2.进入解压文件夹【Win64-Release】，双击【NiViewer】或打开终端运行./NiViewer来开启上位机
3.NiViewer只能看到左ir图和深度图

NiViewer播放oni文件
1.进入文件夹【Win64-Release】，拷贝oni文件到该文件夹下
2.在该文件夹下打开终端
3.输入命令【 .\NiViewer 你的oni文件夹名】，按下回车
****************************************************************************************

*****************************OrbbecViewer上位机使用**************************************
支持相机：【Gemini、Astra Pro Plus、Dabai (DCW2)】
1.解压上位机文件后进入Script文件夹配置相机规则文件
sudo chmod +x ./install.sh
sudo ./install.sh
2.进入解压后文件夹，打开终端运行sudo ./Orbbec_Viewer来开启上位机
3.ir、深度、rgb、点云都能看到
****************************************************************************************

需要确保libusb、ibudev库环境安装已经正常
【查看更多资料：https://developer.orbbec.com.cn/download.html?id=64】