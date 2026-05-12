import json

class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        """Save results to JSON file with exception handling"""
        try:
            # Convert tuple keys to strings if needed
            serializable_result = self._make_serializable(self.result)
            
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(serializable_result, f, indent=4, ensure_ascii=False)
            print(f"✓ Results saved to {self.output_path}")
            return True
        except Exception as e:
            print(f"Error saving JSON: {e}")
            return False

    def _make_serializable(self, obj):
        """Convert non-serializable objects (like tuples) to serializable format"""
        if isinstance(obj, dict):
            return {k: self._make_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._make_serializable(item) for item in obj]
        elif isinstance(obj, tuple):
            return list(obj)  # Convert tuple to list for JSON
        else:
            return obj