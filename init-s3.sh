#!/bin/bash

# Wait for LocalStack to be ready
sleep 5

# Create S3 bucket
awslocal s3 mb s3://firefly-reports

# Run analysis and upload to S3
cd /opt/code
python run_analysis.py

echo "S3 bucket created and analysis report uploaded"