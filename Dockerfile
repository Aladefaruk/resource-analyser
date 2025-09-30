FROM localstack/localstack:latest

# Install Python dependencies
RUN pip install boto3

# Copy analyzer files
COPY analyzer.py /opt/code/
COPY cloud_resources.json /opt/code/
COPY iac_resources.json /opt/code/
COPY run_analysis.py /opt/code/

# Set working directory
WORKDIR /opt/code

# Create S3 bucket and run analysis on startup
COPY init-s3.sh /etc/localstack/init/ready.d/
RUN chmod +x /etc/localstack/init/ready.d/init-s3.sh

EXPOSE 4566