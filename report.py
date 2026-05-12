class Report:
    """Association class - USES-A relationship"""
    
    def __init__(self, analyser, saver):
        self.analyser = analyser  

    def generate(self):
        """Generate complete report"""
        print("\n" + "-" * 30)
        print("Generating report...")
        print("-" * 30)
        
        self.analyser.analyse()
        self.analyser.print_results()
        self.saver.save_json()
        
        print("-" * 30)
        print("Report complete.")
        print("-" * 30)