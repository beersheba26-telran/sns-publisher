from python:3.12-slim
WORKDIR /app
COPY app.py sns_publisher.py requirements.txt ./    
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "app.py"]