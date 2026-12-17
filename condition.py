
disk_usage=88

if disk_usage<70:
 	print("Diskusage is healthy")
elif	disk_usage<=85:
	print("warning: disk usage is increasing")
else:
	print("Critical:disk usage is too high")
