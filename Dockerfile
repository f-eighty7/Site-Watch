# Use an official, lightweight Python base image. 
FROM python:3.12-slim

WORKDIR /app

# Copy only the dependency list first. 
COPY requirements.txt .

# Install dependencies.
# --no-cache-dir keeps the image small by deleting temporary installer files.
RUN pip install --no-cache-dir -r requirements.txt  

COPY main.py .

CMD ["python", "main.py"]