#!/bin/bash

echo "Detecting running Docker containers..."

# Get all running container IDs
RUNNING_CONTAINERS=$(docker ps -q)

if [ -z "$RUNNING_CONTAINERS" ]; then
  echo "No running containers found."
  exit 0
fi

for CONTAINER_ID in $RUNNING_CONTAINERS; do
  IMAGE_ID=$(docker inspect --format='{{.Image}}' "$CONTAINER_ID")
  IMAGE_NAME=$(docker inspect --format='{{.Config.Image}}' "$CONTAINER_ID")

  echo "Stopping container $CONTAINER_ID..."
  docker stop "$CONTAINER_ID"

  echo "Removing container $CONTAINER_ID..."
  docker rm "$CONTAINER_ID"

  echo "Removing image $IMAGE_NAME ($IMAGE_ID)..."
  docker rmi "$IMAGE_NAME" || echo "Image $IMAGE_NAME may be in use or already removed."
done

echo "Cleanup complete."