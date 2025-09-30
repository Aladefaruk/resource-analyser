import boto3
import json
from analyzer import FireflyAnalyzer, load_json_file

def main():
    # Run analysis
    cloud_resources = load_json_file("cloud_resources.json")
    iac_resources = load_json_file("iac_resources.json")
    
    analyzer = FireflyAnalyzer(cloud_resources, iac_resources)
    report = analyzer.analyze()
    
    # Save locally
    with open("analysis_report.json", "w") as f:
        json.dump(report, f, indent=2)
    
    # Upload to S3
    try:
        s3 = boto3.client('s3', endpoint_url='http://localhost:4566')
        s3.upload_file("analysis_report.json", "firefly-reports", "analysis_report.json")
        print("Report uploaded to S3 bucket: firefly-reports")
    except Exception as e:
        print(f"S3 upload failed: {e}")

if __name__ == "__main__":
    main()