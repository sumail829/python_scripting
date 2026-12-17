
try:
	file=open("server.log","r")
	content=file.read()
	print(content)
	file.close()

except FileNotFoundError:
	print("Error: Log file does not exist")
