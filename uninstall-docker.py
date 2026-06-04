import subprocess

commands = [
    "sudo systemctl stop docker",
    "sudo systemctl stop docker.socket",
    "sudo apt-get purge -y docker-ce docker-ce-cli containerd.io docker-compose-plugin docker-buildx-plugin docker-compose",
    "sudo rm -rf /var/lib/docker",
    "sudo rm -rf /var/lib/containerd",
    "sudo rm -rf /etc/docker",
    "sudo rm -rf /run/docker*",
    "sudo rm -rf ~/.docker",
    "sudo rm -rf /usr/local/bin/docker-compose",
    "sudo apt-get autoremove -y",
    "sudo apt-get autoclean"
]

print("🧹 Starting Docker uninstallation...")

for cmd in commands:
    try:
        print(f"➡️ Running: {cmd}")
        subprocess.run(cmd, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running: {cmd}\n{e}")

print("✅ Docker and Docker Compose have been fully uninstalled.")