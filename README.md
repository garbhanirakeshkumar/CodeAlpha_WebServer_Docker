# CodeAlpha Web Server using Docker

## Project Overview
This project demonstrates how to deploy a Python Flask web server inside a Docker container.

## Technologies Used
- Python
- Flask
- Docker
- Ubuntu (WSL 2)

## Features
- Docker image creation
- Container deployment
- Port mapping
- Web server testing
- Container lifecycle management

## How to Run

Build the Docker image:

    sudo docker build -t codealpha-webserver .

Run the container:

    sudo docker run -d --name codealpha-webserver -p 5000:5000 codealpha-webserver

Open in browser:

    http://localhost:5000

## Internship
CodeAlpha DevOps Internship
Task 4: Web Server using Docker
