import subprocess


services=["ssh","nginx","docker"]

for service in services:

	result=subprocess.run(
		["systemctl","is-active",service],
		capture_output=True,
		text=True
	)

	status=result.stdout.strip()

	if result.returncode==0:
		print(f"{service}:Running")
	else:
		print(f"{service}:Not Running")

