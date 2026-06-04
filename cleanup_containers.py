import docker

client = docker.from_env()

running_containers = client.containers.list()

if not running_containers:
    print("No running containers found.")
    exit(0)

for container in running_containers:
    image = container.image
    image_name = image.tags[0] if image.tags else image.short_id

    print(f"Stopping container {container.name} ({container.id})...")
    container.stop()

    print(f"Removing container {container.name}...")
    container.remove()

    try:
        print(f"Removing image {image_name}...")
        client.images.remove(image=image.id, force=True)
    except docker.errors.APIError as e:
        print(f"Failed to remove image {image_name}: {e.explanation}")

print("Cleanup complete.")