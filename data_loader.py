import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        """Load CSV data with exception handling"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = list(reader)
            print(f"✓ Loaded {len(self.students)} students")
            return self.students
        except Exception as e:
            print(f"Error loading file: {e}")
            self.students = []
            return []

    def preview(self, n=5):
        """Preview first n rows"""
        print(f"\nPreview (first {n} rows):")
        for i, student in enumerate(self.students[:n]):
            print(f"  {i+1}. {student}")