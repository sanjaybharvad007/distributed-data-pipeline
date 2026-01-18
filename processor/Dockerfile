
FROM bitnami/spark:3.3
WORKDIR /app
COPY requirements.txt .
USER root
RUN pip install -r requirements.txt
COPY spark_job.py .
CMD ["spark-submit", "--packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.3.0", "spark_job.py"]
