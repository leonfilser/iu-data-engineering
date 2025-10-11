# Use the official lightweight Python 3.11 image as the base
FROM python:3.11-slim

# Set the working directory inside the container to /app
WORKDIR /app

# Copy the local 'dataset' directory into the container at /app/dataset
COPY dataset /app/dataset

# Copy the requirements file to install Python dependencies
COPY requirements.txt .

# Install dependencies listed in requirements.txt without using cache to reduce image size
RUN pip install --no-cache-dir -r requirements.txt


# Copy the main application script into the working directory
COPY main.py .

# Define the default command to run when the container starts
CMD ["python", "main.py"]