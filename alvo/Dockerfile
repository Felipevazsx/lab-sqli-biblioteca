FROM python:3.13-slim@sha256:493c6c74ffc9a9c235ac232846b1fef2820e08dcdf3ac3218b31a9ca074ff66d
ARG VERSAO
ENV TZ="<-03>3" PYTHONDONTWRITEBYTECODE=1
WORKDIR /site
COPY requirements.txt .
RUN pip install --no-cache-dir --only-binary=:all: --require-hashes -r requirements.txt
COPY templates templates
COPY ${VERSAO}/app.py app.py
RUN chmod -R a+rX /site
USER 1000
CMD ["python", "app.py"]
