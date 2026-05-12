import os

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        """Check if the CSV file exists"""
        try:
            if not os.path.exists(self.filename):
                raise FileNotFoundError(f"File {self.filename} not found")
            print(f"✓ File {self.filename} found")
            return True
        except FileNotFoundError as e:
            print(f"Error: {e}")
            return False

    def create_output_folder(self):
        """Create output folder if it doesn't exist"""
        try:
            if not os.path.exists('output'):
                os.makedirs('output')
                print("✓ Output folder created")
            else:
                print("✓ Output folder already exists")
            return True
        except Exception as e:
            print(f"Error creating folder: {e}")
            return False