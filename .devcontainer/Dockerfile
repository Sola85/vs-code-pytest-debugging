FROM debian:trixie-slim AS intermediate
RUN apt update && apt upgrade -y && apt install htop python3 python3-venv -y
WORKDIR /root
RUN python3 -m venv venv 
RUN /root/venv/bin/python -m pip install pytest