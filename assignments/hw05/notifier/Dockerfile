FROM python:3.14-slim
WORKDIR /service
COPY service.py .
RUN useradd --uid 10001 --create-home service && mkdir /data && chown service:service /data
USER 10001
EXPOSE 3905
CMD ["python","service.py","--host","0.0.0.0","--db","/data/notifier.sqlite"]
