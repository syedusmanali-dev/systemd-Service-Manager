FROM python:3.10

WORKDIR /app

# Copy everything from app folder
COPY app/ /app/

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install -r requirements.txt

EXPOSE 8000

CMD ["python", "main.py"]