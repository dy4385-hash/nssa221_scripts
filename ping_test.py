#!/usr/bin/env python3
import os
import subprocess
import time
import sys

#Darren Yang  January 28, 2026

#Variable Field
"""
Most of these variables are storing strings for me to organize the format of some of my prints.
I also have a variable for the gate ip
"""
finished = False
dots = "\t**************************************\n"
ping = "\t****** \033[92mPing Test Troubleshooter\033[0m ******\n"
intro = f"{dots}{ping}{dots}\n\n"
selection = "\tEnter Selection:\n\t1 - Test connectivity to your gateway.\n\t2 - Test for remote connectivity.\n\t3 - Test for DNS resolution.\n\t4 - Display gateway IP Address.\n\n"
desc = "Please enter a \033[1;92mnumber (1-4)\033[0m or \033[1;92m\"Q/q\"\033[0m to quit the program.\t"
res = ""
output = subprocess.run(['ip','r'], capture_output=True, text=True)
ip = output.stdout.splitlines()[0].split()[2]
suc = "Please inform your system administrator that the test was \033[1;93mSUCCESSFUL\033[0m!\n"
fai = "Please inform your system administrator that the test has \033[1;31mFAILED\033[0m!\n"

#Main Code

while(finished != True): # Looping condition until I quit
	os.system('clear') 
	print(intro, selection) #Prints introduction
	res = input(desc).lower()
	os.system('clear')
	
	#Test Connectivity to gateway
	if res == "1":
	     print(f"Testing Connectivity to your gateway ({ip}) ...\n")
	     time.sleep(3)
	     os.system('clear')
	     testg = subprocess.Popen(['ping', '-c', '5', ip], stdout = subprocess.PIPE, stderr = subprocess.PIPE, text = True)
	     print("Running test, please wait.\n")
	     while(testg.poll() is None):
	     	time.sleep(0.5)
	     if (testg.returncode == 0):
	     	os.system('clear')
	     	print(suc)
	     	time.sleep(5)
	     else:
	     	os.system('clear')
	     	print(fai)
	     	time.sleep(5)
	#Test Connectivity to Remote Connection in this case RIT    	
	elif res == "2":
	     print(f"Testing for remote connectivity... trying IP address 129.21.3.17.\n")
	     time.sleep(3)
	     os.system('clear')
	     testg = subprocess.Popen(['ping', '-c', '5', '129.21.3.17'], stdout = subprocess.PIPE, stderr = subprocess.PIPE, text = True)
	     print("Running test, please wait.\n")
	     while(testg.poll() is None):
	     	time.sleep(0.5)
	     if (testg.returncode == 0):
	     	os.system('clear')
	     	print(suc)
	     	time.sleep(5)
	     else:
	     	os.system('clear')
	     	print(fai)
	     	time.sleep(5)
	#Resolving DNS trying www.google.com
	elif res == "3":
	     print(f"Resolving DNS: trying URL...\033[1;93mwww.google.com.\033[0m\n")
	     time.sleep(3)
	     os.system('clear')
	     testg = subprocess.Popen(['ping', '-c', '5', 'www.google.com'], stdout = subprocess.PIPE, stderr = subprocess.PIPE, text = True)
	     print("Running test, please wait.\n")
	     while(testg.poll() is None):
	     	time.sleep(0.5)
	     if (testg.returncode == 0):
	     	os.system('clear')
	     	print(suc)
	     	time.sleep(5)
	     else:
	     	os.system('clear')
	     	print(fai)
	     	time.sleep(5)
	elif res == "4":
	     print(f"Your gateway IP address is \033[93m{ip}\033[0m.")
	     time.sleep(3)
	elif res == "q":
	     print("Quitting program: returning to terminal.\n")
	     time.sleep(3)
	     print("Have a wonderful day!")
	     finished = True
	else:
	     print("You entered an \033[91minvalid option\033[0m!\n\nPlease select a number between 1 through 4.")
sys.exit()
	     

