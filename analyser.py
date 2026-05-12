class DataAnalyser:
    
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        """Method to be overridden by child classes"""
        print("Not implemented — use a child class")

    def print_results(self):
        """Base method to print results"""
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):
    """Child class for Variant B - Country analysis"""
    
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        """Analyse country distribution"""
        countries = {}
        
        for student in self.students:
            country = student.get('country', 'Unknown')
            countries[country] = countries.get(country, 0) + 1
        
        # Using lambda and filter
        total_countries = len(countries)
        
        # Sort countries by count (descending)
        sorted_countries = sorted(countries.items(), key=lambda x: x[1], reverse=True)
        top_3 = sorted_countries[:3]
        
        # Store results
        self.result = {
            'total_students': len(self.students),
            'total_countries': total_countries,
            'top_3': top_3,
            'all_countries': dict(sorted_countries)
        }
        return self.result

    def print_results(self):
        """Overridden method with formatted output"""
        print("\n" + "=" * 40)
        print("     COUNTRY ANALYSIS REPORT")
        print("=" * 40)
        super().print_results()
        print("=" * 40)

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"