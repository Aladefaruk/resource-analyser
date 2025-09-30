# Firefly Asset Management Solution

A DevOps Asset Management solution that analyzes differences between Infrastructure-as-Code (IaC) and actual cloud resources.

## Features

- Compares cloud resources with IaC definitions
- Identifies Missing, Match, and Modified states
- Generates detailed change logs for modifications
- Supports nested property comparison
- LocalStack integration with S3 storage

## Usage

### Local Analysis
```bash
python3 analyzer.py
```

### Docker with LocalStack
```bash
docker build -t firefly-analyzer .
docker run -p 4566:4566 firefly-analyzer
```

## Analysis States

- **Missing**: IaC resource doesn't exist
- **Match**: Resources are identical
- **Modified**: Resources differ in properties

## Example Output

```json
{
  "CloudResourceItem": {...},
  "IacResourceItem": {...},
  "State": "Modified",
  "ChangeLog": [
    {
      "KeyName": "tags.totalAmount",
      "CloudValue": "17kb",
      "IacValue": "22kb"
    }
  ]
}
```