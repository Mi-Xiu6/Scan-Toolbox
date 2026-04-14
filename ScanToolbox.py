import json
import re
import threading
import os
import time

import requests
import socket

# 取消警告
requests.packages.urllib3.disable_warnings()

folder = 'URL'
try:
    if not os.path.exists(folder):
        os.mkdir(folder)
    else:
        pass
except:
    pass

# 子域名字典
submins = "submin.txt"
with open(submins, 'r', encoding='utf-8') as f:
    submin_list = f.read().splitlines()
# 目录字典
admindirs = "admindir.txt"
with open(admindirs, 'r', encoding='utf-8') as f:
    admindir_list = f.read().splitlines()
# 端口字典
port_list = '''7,9,11,13,17,19,21,22,23,25,53,69,80,81,88,89,110,135,161,445,139,137,143,389,443,512,513,514,548,873,1433,1521,2181,3306,3389,3690,4848,5000,5001,5432,5632,5900,5901,5902,6379,7000,7001,7002,8000,8001,8007,8008,8009,8069,8080,8081,8088,8089,8090,8091,9060,9090,9091,9200,9300,10000,11211,27017,27018,50000,1080,888,1158,2100,2424,2601,2604,3128,5984,7080,8010,8082,8083,8084,8085,8086,8087,8222,8443,8686,8888,9000,9001,9002,9003,9004,9005,9006,9007,9008,9009,9010,9043,9080,9081,9418,9999,50030,50060,50070,82,83,84,85,86,87,7003,7004,7005,7006,7007,7008,7009,7010,7070,7071,7072,7073,7074,7075,7076,7077,7078,7079,8002,8003,8004,8005,8006,8200,90,801,8011,8100,8012,8070,99,7777,8028,808,38888,8181,800,18080,8099,8899,8360,8300,8800,8180,3505,8053,1000,8989,28017,49166,3000,41516,880,8484,6677,8016,7200,9085,5555,8280,1980,8161,7890,8060,6080,8880,8020,889,8881,38501,1010,93,6666,100,6789,7060,8018,8022,3050,8787,2000,10001,8013,6888,8040,10021,2011,6006,4000,8055,4430,1723,6060,7788,8066,9898,6001,8801,10040,9998,803,6688,10080,8050,7011,40310,18090,802,10003,8014,2080,7288,8044,9992,8889,5644,8886,9500,58031,9020,8015,8887,8021,8700,91,9900,9191,3312,8186,8735,8380,1234,38080,9088,9988,2110,21245,3333,2046,9061,2375,9011,8061,8093,9876,8030,8282,60465,2222,98,1100,18081,70,8383,5155,92,8188,2517,8062,11324,2008,9231,999,28214,16080,8092,8987,8038,809,2010,8983,7700,3535,7921,9093,11080,6778,805,9083,8073,10002,114,2012,701,8810,8400,9099,8098,8808,20000,8065,8822,15000,9901,11158,1107,28099,12345,2006,9527,51106,688,25006,8045,8023,8029,9997,7048,8580,8585,2001,8035,10088,20022,4001,2013,20808,8095,106,3580,7742,8119,6868,32766,50075,7272,3380,3220,7801,5256,5255,10086,1300,5200,8096,6198,6889,3503,6088,9991,806,5050,8183,8688,1001,58080,1182,9025,8112,7776,7321,235,8077,8500,11347,7081,8877,8480,9182,58000,8026,11001,10089,5888,8196,8078,9995,2014,5656,8019,5003,8481,6002,9889,9015,8866,8182,8057,8399,10010,8308,511,12881,4016,8042,1039,28080,5678,7500,8051,18801,15018,15888,38443,8123,8144,94,9070,1800,9112,8990,3456,2051,9098,444,9131,97,7100,7711,7180,11000,8037,6988,122,8885,14007,8184,7012,8079,9888,9301,59999,49705,1979,8900,5080,5013,1550,8844,4850,206,5156,8813,3030,1790,8802,9012,5544,3721,8980,10009,8043,8390,7943,8381,8056,7111,1500,7088,5881,9437,5655,8102,6000,65486,4443,10025,8024,8333,8666,103,8,9666,8999,9111,8071,9092,522,11381,20806,8041,1085,8864,7900,1700,8036,8032,8033,8111,60022,955,3080,8788,7443,8192,6969,9909,5002,9990,188,8910,9022,10004,866,8582,4300,9101,6879,8891,4567,4440,10051,10068,50080,8341,30001,6890,8168,8955,16788,8190,18060,7041,42424,8848,15693,2521,19010,18103,6010,8898,9910,9190,9082,8260,8445,1680,8890,8649,30082,3013,30000,2480,7202,9704,5233,8991,11366,7888,8780,7129,6600,9443,47088,7791,18888,50045,15672,9089,2585,60,9494,31945,2060,8610,8860,58060,6118,2348,8097,38000,18880,13382,6611,8064,7101,5081,7380,7942,10016,8027,2093,403,9014,8133,6886,95,8058,9201,6443,5966,27000,7017,6680,8401,9036,8988,8806,6180,421,423,57880,7778,18881,812,15004,9110,8213,8868,1213,8193,8956,1108,778,65000,7020,1122,9031,17000,8039,8600,50090,1863,8191,65,6587,8136,9507,132,200,2070,308,5811,3465,8680,7999,7084,18082,3938,18001,9595,442,4433,7171,9084,7567,811,1128,6003,2125,6090,10007,7022,1949,6565,65001,1301,19244,10087,8025,5098,21080,1200,15801,1005,22343,7086,8601,6259,7102,10333,211,10082,18085,180,40000,7021,7702,66,38086,666,6603,1212,65493,96,9053,7031,23454,30088,6226,8660,6170,8972,9981,48080,9086,10118,40069,28780,20153,20021,20151,58898,10066,1818,9914,55351,8343,18000,6546,3880,8902,22222,19045,5561,7979,5203,8879,50240,49960,2007,1722,8913,8912,9504,8103,8567,1666,8720,8197,3012,8220,9039,5898,925,38517,8382,6842,8895,2808,447,3600,3606,9095,45177,19101,171,133,8189,7108,10154,47078,6800,8122,381,1443,15580,23352,3443,1180,268,2382,43651,10099,65533,7018,60010,60101,6699,2005,18002,2009,59777,591,1933,9013,8477,9696,9030,2015,7925,6510,18803,280,5601,2901,2301,5201,302,610,8031,5552,8809,6869,9212,17095,20001,8781,25024,5280,7909,17003,1088,7117,20052,1900,10038,30551,9980,9180,59009,28280,7028,61999,7915,8384,9918,9919,55858,7215,77,9845,20140,8288,7856,1982,1123,17777,8839,208,2886,877,6101,5100,804,983,5600,8402,5887,8322,770,13333,7330,3216,31188,47583,8710,22580,1042,2020,34440,20,7703,65055,8997,6543,6388,8283,7201,4040,61081,12001,3588,7123,2490,4389,1313,19080,9050,6920,299,20046,8892,9302,7899,30058,7094,6801,321,1356,12333,11362,11372,6602,7709,45149,3668,517,9912,9096,8130,7050,7713,40080,8104,13988,18264,8799,55070,23458,8176,9517,9541,9542,9512,8905,11660,1025,44445,44401,17173,436,560,733,968,602,3133,3398,16580,8488,8901,8512,10443,9113,9119,6606,22080,5560,7,5757,1600,8250,10024,10200,333,73,7547,8054,6372,223,3737,9800,9019,8067,45692,15400,15698,9038,37006,2086,1002,9188,8094,8201,8202,30030,2663,9105,10017,4503,1104,8893,40001,27779,3010,7083,5010,5501,309,1389,10070,10069,10056,3094,10057,10078,10050,10060,10098,4180,10777,270,6365,9801,1046,7140,1004,9198,8465,8548,108,30015,8153,1020,50100,8391,34899,7090,6100,8777,8298,8281,7023,3377,9100'''
# 中间件规则
middleware_rules = {
    "Apache": {"headers": [("Server", r"Apache/([\d\.]+)"), ("Server", r"Apache")], "paths": ["/", "/server-status"]},
    "Tomcat": {"headers": [("Server", r"Apache-Coyote/([\d\.]+)"), ("Server", r"Tomcat/([\d\.]+)")],
               "paths": ["/", "/manager/html"]},
    "Nginx": {"headers": [("Server", r"nginx/([\d\.]+)"), ("Server", r"nginx")], "paths": ["/", "/50x.html"]},
    "IIS": {"headers": [("Server", r"Microsoft-IIS/([\d\.]+)"), ("X-Powered-By", r"ASP.NET")],
            "paths": ["/", "/iisstart.htm"]},
    "WebLogic": {"headers": [("Server", r"WebLogic Server/([\d\.]+)")],
                 "paths": ["/console", "/wls-wsat/CoordinatorPortType"]},
    "JBoss": {"headers": [("Server", r"JBoss/([\d\.]+)"), ("Server", r"WildFly/([\d\.]+)")],
              "paths": ["/", "/invoker/JMXInvokerServlet"]},
    "Struts2": {"headers": [("X-Powered-By", r"Struts2/([\d\.]+)")], "paths": ["/", "/struts2-showcase/"]}
}
# 漏洞库
vulnerability_db = {
    "Apache": [
        {"cve": "CVE-2017-9788", "type": "信息泄露/DoS", "ver": (None, "2.2.34"),
         "poc": "GET头：Proxy-Authorization: Digest username=\"test\",nonce=\"\",uri=\"/\",response=\"\""},
        {"cve": "CVE-2017-9798", "type": "权限绕过", "ver": (None, "2.2.34"), "poc": "发送OPTIONS_GET /admin HTTP/1.1"}
    ],
    "Tomcat": [
        {"cve": "CVE-2017-12617", "type": "PUT上传RCE",
         "ver": (("7.0.0", "7.0.81"), ("8.0.0", "8.0.46"), ("8.5.0", "8.5.22"), ("9.0.0", "9.0.0")),
         "poc": "PUT /test.jsp，体：<%Runtime.getRuntime().exec(\"id\");%>"},
        {"cve": "CVE-2020-1938", "type": "AJP文件读取",
         "ver": (("6.0.0", "6.0.53"), ("7.0.0", "7.0.99"), ("8.5.0", "8.5.50"), ("9.0.0", "9.0.30")),
         "poc": "AJP请求访问8009端口"}
    ],
    "Nginx": [
        {"cve": "CVE-2021-23017", "type": "目录穿越", "ver": (("0.6.18", "1.20.0"),),
         "poc": "curl http://target/files../etc/passwd（易触发防护报错）"},
        {"cve": "CVE-2013-4547", "type": "解析漏洞", "ver": (("0.8.41", "1.4.3"), ("1.5.0", "1.5.7")),
         "poc": "上传shell.php%00.jpg并访问"}
    ],
    "IIS": [{"cve": "CVE-2015-1635", "type": "RCE", "ver": (None, None),
             "poc": "GET头：Range: bytes=0-18446744073709551615"}],
    "WebLogic": [{"cve": "CVE-2017-10271", "type": "反序列化RCE",
                  "ver": (("10.3.6.0", "10.3.6.0"), ("12.1.3.0", "12.1.3.0"), ("12.2.1.1.0", "12.2.1.2.0")),
                  "poc": "POST恶意XML到/wls-wsat/CoordinatorPortType"}],
    "JBoss": [{"cve": "CVE-2015-7501", "type": "反序列化RCE", "ver": (None, None),
               "poc": "POST序列化payload到/invoker/JMXInvokerServlet"}],
    "Struts2": [{"cve": "CVE-2017-5638", "type": "RCE", "ver": (("2.3.5", "2.3.31"), ("2.5.0", "2.5.10")),
                 "poc": "POST头Content-Type: %{#context['com.opensymph.xwork.dispatcher.HttpServletResponse'].getWriter().println(\"vuln\")}"}]
}
# 线程数
thread_num = 1500
n_thread = 5000
lock = threading.Lock()
# 请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/123.0.0.0 Safari/537.36'
}
error_msg = "link hit security strategy"

ACSII_TEXT = '''\033[31m
 ::::::::   ::::::::      :::     ::::    :::       ::::::::::: ::::::::   ::::::::  :::        :::::::::   ::::::::  :::    ::: 
:+:    :+: :+:    :+:   :+: :+:   :+:+:   :+:           :+:    :+:    :+: :+:    :+: :+:        :+:    :+: :+:    :+: :+:    :+: 
+:+        +:+         +:+   +:+  :+:+:+  +:+           +:+    +:+    +:+ +:+    +:+ +:+        +:+    +:+ +:+    +:+  +:+  +:+  
+#++:++#++ +#+        +#++:++#++: +#+ +:+ +#+           +#+    +#+    +:+ +#+    +:+ +#+        +#++:++#+  +#+    +:+   +#++:+   
       +#+ +#+        +#+     +#+ +#+  +#+#+#           +#+    +#+    +#+ +#+    +#+ +#+        +#+    +#+ +#+    +#+  +#+  +#+  
#+#    #+# #+#    #+# #+#     #+# #+#   #+#+#           #+#    #+#    #+# #+#    #+# #+#        #+#    #+# #+#    #+# #+#    #+# 
 ########   ########  ###     ### ###    ####           ###     ########   ########  ########## #########   ########  ###    ###                                                                                                                                
    ---- 一款来自雪山盟团队的域名扫描综合工具\033[0m\033[32m
[*] BY.米修
[*] 联系方式: Dr-xiu6
[*] GitHub: https://github.com/Mi-Xiu6/Scan-Toolbox
[*] 使用前要准备一个submin.txt和admindir.txt放在同一个文件夹\033[0m                                                                                                                                                                                                                                                                                                                      
'''
print(ACSII_TEXT, end='')

# 文件保存
result_submin = []
result_admindir = []
result_port = []
result_submin_admindir = []
result_middleware = []

# 主功能入口
while True:
    print('\033[32m============== 功能模式 ==============\033[0m')
    print(
        '\033[31m1.子域名扫描\033[0m \033[32m2.目录枚举\033[0m \033[33m3.端口扫描\033[0m \033[35m4.子域名目录扫描\033[0m \033[34m5.中间件扫描\033[0m \033[36m6.备案查询\033[0m 0.退出')
    choice = input('请选择功能模式:')
    # 子域名扫描
    if choice == '1':
        sub = input("[*]请输入要扫描的域名(baidu.com)：")
        domain_folder = os.path.join(folder, sub)
        try:
            if not os.path.exists(domain_folder):
                os.mkdir(domain_folder)
        except:
            print('[*]创建目录失败！')
        print('[*]开始扫描子域名...')
        start_time = time.time()
        thread1 = []
        result_file = os.path.join(domain_folder, '子域名扫描结果.txt')
        file_lock = threading.Lock()
        for submin in submin_list:
            def submin_scan():
                try:
                    url = f'http://{submin}.{sub}'
                    response = requests.get(url, headers=headers, timeout=1.5, verify=False)
                    response.encoding = 'utf-8'
                    if response.status_code == 200:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[32m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url}'
                        result_submin.append(result)
                        # 实时写入文件
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 301:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[重定向]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [重定向]'
                        result_submin.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 302:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[重定向]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [重定向]'
                        result_submin.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 401:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Unauthorized]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Unauthorized]'
                        result_submin.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 403:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Forbidden]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Forbidden]'
                        result_submin.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 500:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[31m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Internal Server Error]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Internal Server Error]'
                        result_submin.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 502 or response.status_code == 503 or response.status_code == 504:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[31m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Bad Gateway]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Bad Gateway]'
                        result_submin.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                except:
                    pass


            # 启动子线程
            t = threading.Thread(target=submin_scan)
            thread1.append(t)
            t.start()
            if len(thread1) >= thread_num:
                for t in thread1:
                    t.join()
                thread1 = []
        for t in thread1:
            t.join()
        end_time = time.time()
        # 计算耗时
        finish_time = end_time - start_time
        print(f'[*]子域名扫描结果：{len(result_submin)} 个')
        print(f'[*]耗时：{finish_time:.2f} 秒')
        print(f'[*]结果已保存至: {result_file}')
    # 目录枚举
    elif choice == '2':
        sub = input("[*]请输入要扫描的域名(baidu.com)：")
        domain_folder = os.path.join(folder, sub)
        try:
            if not os.path.exists(domain_folder):
                os.makedirs(domain_folder)
        except:
            print('[*]创建目录失败！')
        print('[*]开始目录枚举...')
        start_time = time.time()
        thread2 = []
        result_file = os.path.join(domain_folder, '目录枚举结果.txt')
        file_lock = threading.Lock()
        for admindir in admindir_list:
            def admindir_scan():
                try:
                    url = f'http://{sub}/{admindir}'
                    response = requests.get(url, headers=headers, timeout=1.5, verify=False)
                    response.encoding = 'utf-8'
                    if response.status_code == 200:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[32m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url}'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 301:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[重定向]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [重定向]'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 302:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[重定向]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [重定向]'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 401:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Unauthorized]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Unauthorized]'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 403:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Forbidden]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Forbidden]'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 500:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[31m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Internal Server Error]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Internal Server Error]'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if response.status_code == 502 or response.status_code == 503 or response.status_code == 504:
                        title = re.findall("<title>(.*?)</title>", response.text)[0]
                        msg = f'\033[33m[*]响应\033[0m\033[31m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Bad Gateway]\033[0m'
                        result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Bad Gateway]'
                        result_admindir.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                except:
                    pass


            # 启动子线程
            t = threading.Thread(target=admindir_scan)
            thread2.append(t)
            t.start()
            if len(thread2) >= thread_num:
                for t in thread2:
                    t.join()
                thread2 = []
        for t in thread2:
            t.join()
        end_time = time.time()
        # 计算耗时
        finish_time = end_time - start_time
        print(f'[*]目录枚举结果：{len(result_admindir)} 个')
        print(f'[*]耗时：{finish_time:.2f} 秒')
        print(f'[*]结果已保存至: {result_file}')
    # 端口扫描
    elif choice == '3':
        sub = input("[*]请输入要扫描的域名/IP：")
        domain_folder = os.path.join(folder, sub)
        try:
            if not os.path.exists(domain_folder):
                os.makedirs(domain_folder)
        except:
            print('[*]创建目录失败！')
        print('[*]开始端口扫描...')
        start_time = time.time()
        thread3 = []
        result_file = os.path.join(domain_folder, '端口扫描结果.txt')
        file_lock = threading.Lock()
        for port in port_list.split(','):
            port = int(port.replace('\n', ''))


            def port_scan(p=port):
                try:
                    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    s.settimeout(1.5)
                    s.connect((sub, p))
                    s.close()
                    # 1.远程控制/登录类
                    if p == 22:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mSSH(Linux远程登录/弱口令)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> SSH(Linux远程登录/弱口令)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 23:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mTelnet(明文传输)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> Telnet(明文传输)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 3389:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mRDP(Windows远程桌面/永恒之蓝/弱口令)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> RDP(Windows远程桌面/永恒之蓝/弱口令)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 5900:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mVNC(远程桌面/弱口令)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> VNC(远程桌面/弱口令)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 2.文件共享/内网渗透类
                    if p == 139 or p == 445:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mSMB漏洞/永恒之蓝(MS17-010)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> SMB漏洞/永恒之蓝(MS17-010)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 20 or p == 21:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mFTP(匿名访问/弱口令/目录穿越)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> FTP(匿名访问/弱口令/目录穿越)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 3.数据库类
                    if p == 3306:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mMySQL(未授权/弱口令)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> MySQL(未授权/弱口令)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 1433:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mMSSQL(提权/弱口令)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> MSSQL(提权/弱口令)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 5432:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mPostgreSQL(远程代码执行)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> PostgreSQL(远程代码执行)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 6379:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mRedis(未授权)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> Redis(未授权)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 4.Web服务类
                    if p == 80 or p == 443:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mHTTP/HTTPS(上传/SQL注入/XSS)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> HTTP/HTTPS(上传/SQL注入/XSS)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 8080 or p == 8000 or p == 8001 or p == 8888 or p == 9090:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m'
                        result = f'{sub} -> 端口[{p}] ON'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 7001 or p == 7002 or p == 9080:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mWebLogic、JBoss等中间件\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> WebLogic、JBoss等中间件'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 5.邮件服务
                    if p == 25:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mSMTP\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> SMTP'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 110:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mPOP3\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> POP3'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 143:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mIMAP\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> IMAP'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 465 or p == 995:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31m加密邮箱端口\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> 加密邮箱端口'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 6.DNS/内网服务
                    if p == 53:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mDNS(域传送漏洞/DNS劫持/DDoS反射)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> DNS(域传送漏洞/DNS劫持/DDoS反射)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 88:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mKerberos(域内漏洞)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> Kerberos(域内漏洞)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 389 or p == 636:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mLDAP(未授权/信息泄露)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> LDAP(未授权/信息泄露)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 7.中间件/应用服务器
                    if p == 7001 or p == 7002:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mWebLogic\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> webLogic'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 9080 or p == 9443:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mWebSphere\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> WebSphere'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 8080 or p == 8009:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mTomcat(弱口令/后台上传WAR包)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> Tomcat(弱口令/后台上传WAR包)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 4848:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mGlassFish\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> GlassFish'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 1099 or p == 4444:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mRMI(Java远程代码执行)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> RMI(Java远程代码执行)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 1090:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mJMX(远程代码执行)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> JMX(远程代码执行)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    # 8.其他
                    if p == 5601:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mKibana\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> Kibana'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 5000:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mFlask/Django(RCE)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> Flask/Django(RCE)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                    if p == 2049:
                        msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[32mON\033[0m -> \033[31mNFS(文件权限越界)\033[0m'
                        result = f'{sub} -> 端口[{p}] ON -> NFS(文件权限越界)'
                        result_port.append(result)
                        with file_lock:
                            with open(result_file, 'a', encoding='utf-8') as f:
                                f.write(f'{result}\n')
                        with lock:
                            print(msg)
                except:
                    msg = f'\033[33m{sub}\033[0m -> \033[33m端口\033[0m[{p}] \033[31mOFF\033[0m'
                    result = f'{sub} -> 端口[{p}] OFF'
                    result_port.append(result)
                    with file_lock:
                        with open(result_file, 'a', encoding='utf-8') as f:
                            f.write(f'{result}\n')
                    with lock:
                        print(msg)


            # 启动子线程
            t = threading.Thread(target=port_scan)
            thread3.append(t)
            t.start()
            if len(thread3) >= thread_num:
                for t in thread3:
                    t.join()
                thread3 = []
        for t in thread3:
            t.join()
        # 计算耗时
        end_time = time.time()
        finish_time = end_time - start_time
        print(f'[*]端口扫描结果：{len(result_port)} 个')
        print(f'[*]耗时：{finish_time:.2f} 秒')
        print(f'[*]结果已保存至: {result_file}')
    # 子域名目录扫描
    elif choice == '4':
        sub = input("\033[32m[*]请输入要扫描的域名(baidu.com)[扫描时间会很长]：\033[0m").strip()
        # 创建子文件夹
        domain_folder = os.path.join(folder, sub)
        try:
            if not os.path.exists(domain_folder):
                os.makedirs(domain_folder)
        except:
            print('[*]创建目录失败！')
        print('[*]开始子域名目录扫描...')
        start_time = time.time()
        thread4 = []
        result_file = os.path.join(domain_folder, '子域名目录枚举结果.txt')
        file_lock = threading.Lock()
        for submin in submin_list:
            for admindir in admindir_list:
                def submin_admindir_scan(submin=submin, admindir=admindir):
                    try:
                        url = f'http://{submin}.{sub}/{admindir}'
                        response = requests.get(url, headers=headers, timeout=1.5, verify=False)
                        response.encoding = 'utf-8'
                        if response.status_code == 200:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[32m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url}'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                        elif response.status_code == 301:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[重定向]\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [重定向]'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                        elif response.status_code == 302:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[重定向]\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [重定向]'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                        elif response.status_code == 401:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Unauthorized]\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Unauthorized]'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                        elif response.status_code == 403:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[33m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Forbidden]\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Forbidden]'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                        elif response.status_code == 500:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[31m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Internal Server Error]\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Internal Server Error]'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                        elif response.status_code in [502, 503, 504]:
                            title = re.findall("<title>(.*?)</title>", response.text)[0]
                            msg = f'\033[33m[*]响应\033[0m\033[31m[{response.status_code}]\033[0m -> \033[33m长度\033[0m\033[32m[{len(response.text)}]\033[0m -> \033[33m标题\033[0m\033[32m[{title}]\033[0m -> \033[33m{url}\033[0m -> \033[36m[Bad Gateway]\033[0m'
                            result = f'响应[{response.status_code}] -> 长度[{len(response.text)}] -> 标题[{title}] -> {url} -> [Bad Gateway]'
                            result_admindir.append(result)
                            with file_lock:
                                with open(result_file, 'a', encoding='utf-8') as f:
                                    f.write(f'{result}\n')
                            with lock:
                                print(msg)
                    except:
                        pass


                # 启动子线程
                t = threading.Thread(target=submin_admindir_scan)
                thread4.append(t)
                t.start()
                if len(thread4) >= n_thread:
                    for t in thread4:
                        t.join()
                    thread4 = []
        # 等待剩余线程完成
        for t in thread4:
            t.join()
        end_time = time.time()
        # 计算耗时
        finish_time = end_time - start_time
        print(f'[*]子域名目录扫描结果：{len(result_admindir)} 个')
        print(f'[*]耗时：{finish_time:.2f} 秒')
        print(f'[*]结果已保存至: {result_file}')
    # 中间件扫描
    elif choice == '5':
        print('\033[34m1.单目标  2.批量  0.退出\033[0m')
        choice = input('\033[33m请选择:\033[0m')
        if choice == '0':
            print("退出")
            continue
        elif choice == '1':
            sub = input('[*]请输入扫描的域名: ')
            clean_sub = sub.replace("http://", "").replace("https://", "").replace(":", "_").replace("/", "_")
            domain_folder = os.path.join(folder, clean_sub)
            try:
                if not os.path.exists(domain_folder):
                    os.mkdir(domain_folder)
            except:
                print('[*]创建目录失败！')
            print('[*]开始扫描域名中间件...')
            start_time = time.time()
            result_file = os.path.join(domain_folder, '子域中间件扫描结果.txt')
            file_lock = threading.Lock()
            if not sub.startswith(("http://", "https://")):
                domain_check = sub.split(":")[0] if ":" in sub else sub
                try:
                    socket.create_connection((domain_check, 80), timeout=2.5)
                    url = f"http://{sub}"
                except:
                    url = f"https://{sub}"
            else:
                url = sub
            if "http://" in url and ":" not in url.split("http://")[1]:
                url += ":80"
            elif "https://" in url and ":" not in url.split("https://")[1]:
                url += ":443"
            url = url.rstrip("/")
            resp = None
            ok = False
            sec_err = False
            try:
                resp = requests.get(f"{url}/", headers=headers, timeout=1.5, verify=False, allow_redirects=True)
                ok = True
                sec_err = error_msg in resp.text
            except Exception as e:
                print(f"[!] 请求失败：{e}")
            if not ok:
                for mw in middleware_rules:
                    for path in middleware_rules[mw]["paths"]:
                        try:
                            r = requests.get(f"{url}{path}", headers=headers, timeout=1.5, verify=False,
                                             allow_redirects=True)
                            resp = r
                            ok = True
                            break
                        except:
                            continue
                    if ok:
                        break
            mw_name = "未知中间件"
            mw_ver = "未知版本"
            if ok:
                resp_url = resp.url
                scheme = "http://" if "http://" in resp_url else "https://"
                domain = resp_url.split(scheme)[1].split("/")[0]
                full_domain = f"{scheme}{domain}"
                for mw, rule in middleware_rules.items():
                    header_match = False
                    for h, p in rule["headers"]:
                        if h in resp.headers and re.search(p, resp.headers[h]):
                            header_match = True
                            break
                    path_match = False
                    for p in rule["paths"]:
                        try:
                            r = requests.get(f"{full_domain}{p}", headers=headers, timeout=1.5, verify=False,
                                             allow_redirects=True)
                            if re.search(r"([\d\.]+|mw)", r.text):
                                path_match = True
                                break
                        except:
                            continue
                    if header_match or path_match:
                        mw_name = mw
                        for h, p in middleware_rules[mw]["headers"]:
                            if h in resp.headers:
                                m = re.search(p, resp.headers[h])
                                if m:
                                    mw_ver = m.group(1) if len(m.groups()) > 0 else "未知版本"
                                    break
                        if mw_ver == "未知版本":
                            for path in middleware_rules[mw]["paths"]:
                                try:
                                    r = requests.get(f"{full_domain}{path}", headers=headers, timeout=1.5, verify=False,
                                                     allow_redirects=True)
                                    m = re.search(r"([\d\.]+)", r.text)
                                    if m:
                                        mw_ver = m.group(1)
                                        break
                                except:
                                    continue
                        break
            vulns = []
            if mw_name in vulnerability_db and mw_ver != "未知版本":
                for v in vulnerability_db[mw_name]:
                    matched = False
                    try:
                        v1l = list(map(int, mw_ver.split(".")))
                        if isinstance(v["ver"][0], tuple):
                            for minv, maxv in v["ver"]:
                                match_flag = True
                                if minv and maxv:
                                    minl = list(map(int, minv.split(".")))
                                    maxl = list(map(int, maxv.split(".")))
                                    ml = max(len(v1l), len(minl), len(maxl))
                                    v1l += [0] * (ml - len(v1l))
                                    minl += [0] * (ml - len(minl))
                                    maxl += [0] * (ml - len(maxl))
                                    ge_min = True
                                    le_max = True
                                    for a, b, c in zip(v1l, minl, maxl):
                                        if a < b:
                                            ge_min = False
                                        if a > c:
                                            le_max = False
                                    if ge_min and le_max:
                                        matched = True
                                        break
                                elif minv is None and maxv is None:
                                    matched = True
                                    break
                                elif minv is None:
                                    maxl = list(map(int, maxv.split(".")))
                                    ml = max(len(v1l), len(maxl))
                                    v1l += [0] * (ml - len(v1l))
                                    maxl += [0] * (ml - len(maxl))
                                    le_max = True
                                    for a, b in zip(v1l, maxl):
                                        if a > b:
                                            le_max = False
                                    if le_max:
                                        matched = True
                                        break
                                elif maxv is None:
                                    minl = list(map(int, minv.split(".")))
                                    ml = max(len(v1l), len(minl))
                                    v1l += [0] * (ml - len(v1l))
                                    minl += [0] * (ml - len(minl))
                                    ge_min = True
                                    for a, b in zip(v1l, minl):
                                        if a < b:
                                            ge_min = False
                                    if ge_min:
                                        matched = True
                                        break
                        else:
                            minv, maxv = v["ver"]
                            match_flag = True
                            if minv and maxv:
                                minl = list(map(int, minv.split(".")))
                                maxl = list(map(int, maxv.split(".")))
                                ml = max(len(v1l), len(minl), len(maxl))
                                v1l += [0] * (ml - len(v1l))
                                minl += [0] * (ml - len(minl))
                                maxl += [0] * (ml - len(maxl))
                                ge_min = True
                                le_max = True
                                for a, b, c in zip(v1l, minl, maxl):
                                    if a < b:
                                        ge_min = False
                                    if a > c:
                                        le_max = False
                                if ge_min and le_max:
                                    matched = True
                            elif minv is None and maxv is None:
                                matched = True
                            elif minv is None:
                                maxl = list(map(int, maxv.split(".")))
                                ml = max(len(v1l), len(maxl))
                                v1l += [0] * (ml - len(v1l))
                                maxl += [0] * (ml - len(maxl))
                                le_max = True
                                for a, b in zip(v1l, maxl):
                                    if a > b:
                                        le_max = False
                                if le_max:
                                    matched = True
                            elif maxv is None:
                                minl = list(map(int, minv.split(".")))
                                ml = max(len(v1l), len(minl))
                                v1l += [0] * (ml - len(v1l))
                                minl += [0] * (ml - len(minl))
                                ge_min = True
                                for a, b in zip(v1l, minl):
                                    if a < b:
                                        ge_min = False
                                if ge_min:
                                    matched = True
                    except:
                        pass
                    if matched:
                        vulns.append(v)

            print(f"[*] 中间件：{mw_name} | 版本：{mw_ver} | 漏洞数：{len(vulns)}")
            result_text = f"目标: {url}\n中间件: {mw_name}\n版本: {mw_ver}\n漏洞数: {len(vulns)}\n"
            if vulns:
                print("漏洞详情：")
                result_text += "漏洞详情:\n"
                for i, v in enumerate(vulns, 1):
                    vuln_info = f"  {i}. CVE: {v['cve']} | 类型: {v['type']} | POC: {v['poc']}"
                    print(f"  {i}. CVE：{v['cve']} | POC：{v['poc']}")
                    result_text += vuln_info + "\n"
            with open(result_file, 'w', encoding='utf-8') as f:
                f.write(result_text)
            end_time = time.time()
            finish_time = end_time - start_time
            print(f'\n[*]中间件扫描完成')
            print(f'[*]耗时：{finish_time:.2f} 秒')
            print(f'[*]结果已保存至: {result_file}')
        elif choice == '2':
            file_path = input('[*]请输入扫描的文件路径: ').strip()
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    targets = [line.strip() for line in f if line.strip()]
            except Exception as e:
                print(f'[!] 文件读取失败：{e}')
                continue
            if not targets:
                print('[!] 目标列表为空')
                continue
            timestamp = time.strftime('%Y%m%d_%H%M%S')
            domain_folder = os.path.join(folder, f'批量中间件扫描_{timestamp}')
            try:
                if not os.path.exists(domain_folder):
                    os.makedirs(domain_folder)
            except:
                print('[*]创建目录失败！')
            print(f'[*]开始批量扫描 {len(targets)} 个目标...')
            start_time = time.time()
            result_file = os.path.join(domain_folder, '批量扫描结果.txt')
            file_lock = threading.Lock()
            thread_pool = []
            counter = [0]


            def scan_single_target(target_url):
                try:
                    url = target_url
                    if not url.startswith(("http://", "https://")):
                        domain_check = url.split(":")[0] if ":" in url else url
                        try:
                            socket.create_connection((domain_check, 80), timeout=1.5)
                            url = f"http://{url}"
                        except:
                            url = f"https://{url}"
                    if "http://" in url and ":" not in url.split("http://")[1]:
                        url += ":80"
                    elif "https://" in url and ":" not in url.split("https://")[1]:
                        url += ":443"
                    url = url.rstrip("/")
                    resp = None
                    ok = False
                    try:
                        resp = requests.get(f"{url}/", headers=headers, timeout=1.5, verify=False, allow_redirects=True)
                        ok = True
                    except Exception as e:
                        with lock:
                            print(f"[!] 请求失败 {url}：{e}")
                    if not ok:
                        for mw in middleware_rules:
                            for path in middleware_rules[mw]["paths"]:
                                try:
                                    r = requests.get(f"{url}{path}", headers=headers, timeout=1.5, verify=False,
                                                     allow_redirects=True)
                                    resp = r
                                    ok = True
                                    break
                                except:
                                    continue
                            if ok:
                                break
                    mw_name = "未知中间件"
                    mw_ver = "未知版本"
                    if ok:
                        resp_url = resp.url
                        scheme = "http://" if "http://" in resp_url else "https://"
                        domain_part = resp_url.split(scheme)[1].split("/")[0]
                        full_domain = f"{scheme}{domain_part}"

                        for mw, rule in middleware_rules.items():
                            header_match = False
                            for h, p in rule["headers"]:
                                if h in resp.headers and re.search(p, resp.headers[h]):
                                    header_match = True
                                    break
                            path_match = False
                            for p in rule["paths"]:
                                try:
                                    r = requests.get(f"{full_domain}{p}", headers=headers, timeout=1.5, verify=False,
                                                     allow_redirects=True)
                                    if re.search(r"([\d\.]+|mw)", r.text):
                                        path_match = True
                                        break
                                except:
                                    continue
                            if header_match or path_match:
                                mw_name = mw
                                for h, p in middleware_rules[mw]["headers"]:
                                    if h in resp.headers:
                                        m = re.search(p, resp.headers[h])
                                        if m:
                                            mw_ver = m.group(1) if len(m.groups()) > 0 else "未知版本"
                                            break
                                if mw_ver == "未知版本":
                                    for path in middleware_rules[mw]["paths"]:
                                        try:
                                            r = requests.get(f"{full_domain}{path}", headers=headers, timeout=1.5,
                                                             verify=False, allow_redirects=True)
                                            m = re.search(r"([\d\.]+)", r.text)
                                            if m:
                                                mw_ver = m.group(1)
                                                break
                                        except:
                                            continue
                                break
                    vulns = []
                    if mw_name in vulnerability_db and mw_ver != "未知版本":
                        for v in vulnerability_db[mw_name]:
                            matched = False
                            try:
                                v1l = list(map(int, mw_ver.split(".")))
                                ver_ranges = v["ver"]

                                if isinstance(ver_ranges[0], tuple):
                                    for minv, maxv in ver_ranges:
                                        if minv and maxv:
                                            minl = list(map(int, minv.split(".")))
                                            maxl = list(map(int, maxv.split(".")))
                                            ml = max(len(v1l), len(minl), len(maxl))
                                            v1l_padded = v1l + [0] * (ml - len(v1l))
                                            minl_padded = minl + [0] * (ml - len(minl))
                                            maxl_padded = maxl + [0] * (ml - len(maxl))
                                            ge_min = all(a >= b for a, b in zip(v1l_padded, minl_padded))
                                            le_max = all(a <= c for a, c in zip(v1l_padded, maxl_padded))
                                            if ge_min and le_max:
                                                matched = True
                                                break
                                        elif minv is None and maxv is None:
                                            matched = True
                                            break
                                        elif minv is None:
                                            maxl = list(map(int, maxv.split(".")))
                                            ml = max(len(v1l), len(maxl))
                                            v1l_padded = v1l + [0] * (ml - len(v1l))
                                            maxl_padded = maxl + [0] * (ml - len(maxl))
                                            if all(a <= b for a, b in zip(v1l_padded, maxl_padded)):
                                                matched = True
                                                break
                                        elif maxv is None:
                                            minl = list(map(int, minv.split(".")))
                                            ml = max(len(v1l), len(minl))
                                            v1l_padded = v1l + [0] * (ml - len(v1l))
                                            minl_padded = minl + [0] * (ml - len(minl))
                                            if all(a >= b for a, b in zip(v1l_padded, minl_padded)):
                                                matched = True
                                                break
                                else:
                                    minv, maxv = ver_ranges
                                    if minv and maxv:
                                        minl = list(map(int, minv.split(".")))
                                        maxl = list(map(int, maxv.split(".")))
                                        ml = max(len(v1l), len(minl), len(maxl))
                                        v1l_padded = v1l + [0] * (ml - len(v1l))
                                        minl_padded = minl + [0] * (ml - len(minl))
                                        maxl_padded = maxl + [0] * (ml - len(maxl))
                                        ge_min = all(a >= b for a, b in zip(v1l_padded, minl_padded))
                                        le_max = all(a <= c for a, c in zip(v1l_padded, maxl_padded))
                                        matched = ge_min and le_max
                                    elif minv is None and maxv is None:
                                        matched = True
                                    elif minv is None:
                                        maxl = list(map(int, maxv.split(".")))
                                        ml = max(len(v1l), len(maxl))
                                        v1l_padded = v1l + [0] * (ml - len(v1l))
                                        maxl_padded = maxl + [0] * (ml - len(maxl))
                                        matched = all(a <= b for a, b in zip(v1l_padded, maxl_padded))
                                    elif maxv is None:
                                        minl = list(map(int, minv.split(".")))
                                        ml = max(len(v1l), len(minl))
                                        v1l_padded = v1l + [0] * (ml - len(v1l))
                                        minl_padded = minl + [0] * (ml - len(minl))
                                        matched = all(a >= b for a, b in zip(v1l_padded, minl_padded))
                            except:
                                pass
                            if matched:
                                vulns.append(v)
                    result_line = f"目标: {url} | 中间件: {mw_name} | 版本: {mw_ver} | 漏洞数: {len(vulns)}"
                    if vulns:
                        result_line += " | 漏洞: " + ", ".join([v['cve'] for v in vulns])
                    with file_lock:
                        with open(result_file, 'a', encoding='utf-8') as f:
                            f.write(result_line + "\n")
                    with lock:
                        counter[0] += 1
                        print(f"[{counter[0]}/{len(targets)}] {result_line}")
                except Exception as e:
                    with lock:
                        print(f"[!] 扫描失败 {target_url}：{e}")


            for target in targets:
                # 启动子线程
                t = threading.Thread(target=scan_single_target, args=(target,))
                thread_pool.append(t)
                t.start()
                if len(thread_pool) >= thread_num:
                    for t in thread_pool:
                        t.join()
                    thread_pool = []
            for t in thread_pool:
                t.join()
            end_time = time.time()
            # 计算耗时
            finish_time = end_time - start_time
            print(f'\n[*]批量扫描完成！共扫描 {len(targets)} 个目标')
            print(f'[*]耗时：{finish_time:.2f} 秒')
            print(f'[*]结果已保存至: {result_file}')
    # 备案查询
    elif choice == '6':
        sub = input('[*]请输入域名: ')
        url = 'https://www.huodaidaohang.cn/commontools/php/apihz.php?action=icp-query&domain=' + sub
        response = requests.get(url)
        try:
            print(json.loads(response.text))
        except:
            print('查询不到')
    elif choice == '0':
        break
    else:
        print('[*]请输入正确的选项')
