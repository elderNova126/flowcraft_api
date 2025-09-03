#!/bin/bash

# Pull the latest images
docker-compose pull

# Build the services
docker-compose build

# Run the services in detached mode
docker-compose up -d