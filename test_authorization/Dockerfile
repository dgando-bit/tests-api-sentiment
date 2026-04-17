FROM python:3.12-slim

WORKDIR /app

RUN pip install requests

COPY test_authz.py .

ENV API_ADDR=api
ENV LOG=1

ENTRYPOINT ["python", "test_authz.py"]