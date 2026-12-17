from pathlib import Path

log_file=Path("/var/log/syslog")

if log_file.exists():
	print("Log file exists")
else:
	print("Log file missing")


folder=Path("/tmp/devops")

folder.mkdir(parents=True,exist_ok=True)

file=folder /"server.log"

file.write_text("Server started successfully")
print(file.read_text())
