
def check_disk(usage):
	if usage>85:
		print("critical")
	else:
		print("helathy")


check_disk(80)
check_disk(90)
