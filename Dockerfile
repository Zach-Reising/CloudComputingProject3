FROM python:3.11-alpine

WORKDIR /home

RUN mkdir -p /home/data/output/

COPY ./scripts.py /home/
COPY ./IF.txt /home/data/
COPY ./AlwaysRememberUsThisWay.txt /home/data/

CMD ["python", "scripts.py"]