import time
import docker

client = docker.from_env()  # talks to dockerd over /var/run/docker.sock

start = time.perf_counter()
box = client.containers.run("python:3.12-slim", "sleep infinity", detach=True)
result = box.exec_run(["python3", "-c", "print(2+2)"])
elapsed = time.perf_counter() - start

print("exit code:", result.exit_code)
print("output:", result.output.decode().strip())
print(f"create to first result: {elapsed:.2f} s")

box.remove(force=True)
