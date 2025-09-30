import json
from typing import Dict, List, Any, Optional


class FireflyAnalyzer:
    def __init__(self, cloud_resources: List[Dict], iac_resources: List[Dict]):
        self.cloud_resources = cloud_resources
        self.iac_resources = {r.get('id'): r for r in iac_resources}
    
    def analyze(self) -> List[Dict]:
        return [self._analyze_resource(resource) for resource in self.cloud_resources]
    
    def _analyze_resource(self, cloud_resource: Dict) -> Dict:
        resource_id = cloud_resource.get('id')
        iac_resource = self.iac_resources.get(resource_id)
        
        if not iac_resource:
            return {
                "CloudResourceItem": cloud_resource,
                "IacResourceItem": {},
                "State": "Missing",
                "ChangeLog": []
            }
        
        changes = self._compare_resources(cloud_resource, iac_resource)
        state = "Match" if not changes else "Modified"
        
        return {
            "CloudResourceItem": cloud_resource,
            "IacResourceItem": iac_resource,
            "State": state,
            "ChangeLog": changes
        }
    
    def _compare_resources(self, cloud: Dict, iac: Dict) -> List[Dict]:
        changes = []
        self._deep_compare(cloud, iac, "", changes)
        return changes
    
    def _deep_compare(self, cloud_val: Any, iac_val: Any, path: str, changes: List[Dict]):
        if isinstance(cloud_val, dict) and isinstance(iac_val, dict):
            for key in set(cloud_val.keys()) | set(iac_val.keys()):
                new_path = f"{path}.{key}" if path else key
                cloud_item = cloud_val.get(key)
                iac_item = iac_val.get(key)
                
                if cloud_item != iac_item:
                    if isinstance(cloud_item, dict) and isinstance(iac_item, dict):
                        self._deep_compare(cloud_item, iac_item, new_path, changes)
                    else:
                        changes.append({
                            "KeyName": new_path,
                            "CloudValue": str(cloud_item) if cloud_item is not None else None,
                            "IacValue": str(iac_item) if iac_item is not None else None
                        })
        elif cloud_val != iac_val:
            changes.append({
                "KeyName": path,
                "CloudValue": str(cloud_val) if cloud_val is not None else None,
                "IacValue": str(iac_val) if iac_val is not None else None
            })


def load_json_file(filepath: str) -> List[Dict]:
    with open(filepath, 'r') as f:
        return json.load(f)


def save_report(report: List[Dict], filepath: str):
    with open(filepath, 'w') as f:
        json.dump(report, f, indent=2)


if __name__ == "__main__":
    cloud_resources = load_json_file("cloud_resources.json")
    iac_resources = load_json_file("iac_resources.json")
    
    analyzer = FireflyAnalyzer(cloud_resources, iac_resources)
    report = analyzer.analyze()
    
    save_report(report, "analysis_report.json")
    print("Analysis complete. Report saved to analysis_report.json")