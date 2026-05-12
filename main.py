from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import CountryAnalyser


def main():
    print("=" * 50)
    print("         STUDENT DATA ANALYSIS SYSTEM")
    print("=" * 50)

    # Task: File and folder checking with os module
    fm = FileManager('students.csv')
    
    if not fm.check_file():
        print("Please ensure students.csv exists in the current directory")
        return
    
    fm.create_output_folder()

    # CSV reading
    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    if not dl.students:
        print("No data loaded. Exiting...")
        return

    # Create analyser
    analyser = CountryAnalyser(dl.students)
    print(f"\n{analyser}")

    # Run analysis
    analyser.analyse()

    # Polymorphism demonstration with another analyser type
    # Creating a second analyser (GpaAnalyser - Variant A) for polymorphism
    # Using filter to create a sample for demonstration
    sample_students = dl.students[:10]  # Small sample for second analyser
    
    # Simple GPA analyser for polymorphism demo
    class GpaAnalyser(CountryAnalyser):
        def analyse(self):
            gpas = []
            for student in self.students:
                try:
                    gpa = float(student.get('GPA', 0))
                    gpas.append(gpa)
                except (ValueError, TypeError):
                    continue
            
            if gpas:
                # Using lambda with max/min
                avg_gpa = sum(gpas) / len(gpas)
                max_gpa = max(gpas, key=lambda x: x)
                min_gpa = min(gpas, key=lambda x: x)
                high_performers = len(list(filter(lambda x: x > 3.5, gpas)))
            else:
                avg_gpa = max_gpa = min_gpa = high_performers = 0
            
            self.result = {
                'total_students': len(self.students),
                'average_gpa': round(avg_gpa, 2),
                'max_gpa': max_gpa,
                'min_gpa': min_gpa,
                'high_performers': high_performers
            }
            return self.result
        
        def print_results(self):
            print("\n" + "=" * 40)
            print("       GPA ANALYSIS REPORT")
            print("=" * 40)
            super().print_results()
            print("=" * 40)
        
        def __str__(self):
            return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"

    # Task 5 - Polymorphism
    print("\n" + "=" * 50)
    print("Running all analysers (Polymorphism demonstration):")
    print("=" * 50)

    analysers = [
        CountryAnalyser(dl.students),
        GpaAnalyser(sample_students)
    ]

    for a in analysers:
        print(f"\n{'-' * 30}")
        print(a)
        a.analyse()
        a.print_results()

    # Task 4 - Association (Report class)
    saver = ResultSaver(analyser.result, 'output/result.json')
    report = Report(analyser, saver)
    report.generate()

    print("\n" + "=" * 50)
    print("Program completed successfully!")
    print("=" * 50)


if __name__== "__main__":
    main()