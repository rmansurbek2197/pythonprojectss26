class BMITracker:
    def __init__(self):
        self.users = {}

    def add_user(self, name, weight, height):
        self.users[name] = {'weight': weight, 'height': height}

    def calculate_bmi(self, name):
        user = self.users[name]
        weight = user['weight']
        height = user['height']
        bmi = weight / (height ** 2)
        return bmi

    def classify_bmi(self, name):
        bmi = self.calculate_bmi(name)
        if bmi < 18.5:
            return 'Underweight'
        elif bmi < 25:
            return 'Normal weight'
        elif bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'

    def update_weight(self, name, new_weight):
        self.users[name]['weight'] = new_weight

    def update_height(self, name, new_height):
        self.users[name]['height'] = new_height

    def get_bmi_report(self, name):
        bmi = self.calculate_bmi(name)
        classification = self.classify_bmi(name)
        return f'Name: {name}, BMI: {bmi:.2f}, Classification: {classification}'

    def get_all_users_report(self):
        report = ''
        for name in self.users:
            report += self.get_bmi_report(name) + '\n'
        return report

def main():
    tracker = BMITracker()
    while True:
        print('1. Add user')
        print('2. Calculate BMI')
        print('3. Classify BMI')
        print('4. Update weight')
        print('5. Update height')
        print('6. Get BMI report')
        print('7. Get all users report')
        print('8. Exit')
        choice = input('Enter your choice: ')
        if choice == '1':
            name = input('Enter name: ')
            weight = float(input('Enter weight (kg): '))
            height = float(input('Enter height (m): '))
            tracker.add_user(name, weight, height)
        elif choice == '2':
            name = input('Enter name: ')
            print(f'BMI: {tracker.calculate_bmi(name):.2f}')
        elif choice == '3':
            name = input('Enter name: ')
            print(f'Classification: {tracker.classify_bmi(name)}')
        elif choice == '4':
            name = input('Enter name: ')
            new_weight = float(input('Enter new weight (kg): '))
            tracker.update_weight(name, new_weight)
        elif choice == '5':
            name = input('Enter name: ')
            new_height = float(input('Enter new height (m): '))
            tracker.update_height(name, new_height)
        elif choice == '6':
            name = input('Enter name: ')
            print(tracker.get_bmi_report(name))
        elif choice == '7':
            print(tracker.get_all_users_report())
        elif choice == '8':
            break
        else:
            print('Invalid choice. Please try again.')

if __name__ == '__main__':
    main()