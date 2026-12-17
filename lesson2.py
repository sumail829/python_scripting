server=[
	"192.168.1.0",
	"192.168.1.1",
	"192.168.1.2"
]

print(server)
print(server[1])
server.append("192.168.1.4")
server.remove(server[2])
print(len(server))
print(server)
