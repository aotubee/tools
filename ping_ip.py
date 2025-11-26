#!/usr/bin/env python3
# coding=utf-8

import subprocess
import multiprocessing

def check_alive(ip):
    result=subprocess.call("ping -w 4 -n %s" %ip, stdout=subprocess.PIPE,shell=True)
    if result==0:
        str=subprocess.getoutput('ping -w 4 -n %s' %ip)
        info=(str.split()[-2].split('/')[1])
        print ("Network reachable,timeout:%s ip:%s" %(info,ip))
        with open('tmp/NetReachable_IP.log','a') as f:
            f.write(ip + '\n')
    else:
        print ('Network unreachable:%s' %ip)

if __name__=="__main__":
    ips="192.168.101."
    for i in list(range(1,255)):
        ip = ips + str(i)
        print("IP Address:")
        check_alive(ip)
