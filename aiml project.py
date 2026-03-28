class SimpleLinearRegression:
    def __init__(self):
        self.m = 0.0 
        self.c = 0.0 
        self.trained = False

    def train(self, x_list, y_list):
        n = len(x_list)
        if n < 2:
            self.trained = False
            return
        
        sum_x = sum(x_list)
        sum_y = sum(y_list)
        sum_xx = sum(x * x for x in x_list)
        sum_xy = sum(x * y for i, x in enumerate(x_list) for j, y in enumerate(y_list) if i == j)


        denominator = (n * sum_xx) - (sum_x ** 2)
        if denominator == 0:
            return
        
        self.m = (n * sum_xy - sum_x * sum_y) / denominator
        self.c = (sum_y - self.m * sum_x) / n
        self.trained = True

    def predict(self, x):
        return (self.m * x) + self.c

class ProjectManager:
    def __init__(self):
        self.file_name = "database.txt"
        self.ai = SimpleLinearRegression()
        self.refresh_ai()

    def refresh_ai(self):
        x, y = self.load_all()
        if len(x) >= 2:
            self.ai.train(x, y)

    def load_all(self):
        x, y = [], []
        try:
            with open(self.file_name, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) == 2:
                        x.append(float(parts[0]))
                        y.append(float(parts[1]))
        except:
            pass
        return x, y

    def add(self, h, g):
        with open(self.file_name, "a") as f:
            f.write(f"{h},{g}\n")
        self.refresh_ai()

    def modify(self, index, new_h, new_g):
        x, y = self.load_all()
        if 0 <= index < len(x):
            x[index] = new_h
            y[index] = new_g
            with open(self.file_name, "w") as f:
                for i in range(len(x)):
                    f.write(f"{x[i]},{y[i]}\n")
            self.refresh_ai()
            return True
        return False

    def clear(self):
        with open(self.file_name, "w") as f:
            f.write("")
        self.ai.trained = False

def main():
    pm = ProjectManager()
    
    while True:
        print("\n" + "="*35)
        print("  AI GRADE TRACKER - VERSION 2.0  ")
        print("="*35)
        print("1. Add New Record")
        print("2. View History & Edit")
        print("3. Predict Final Grade")
        print("4. Reset All Data")
        print("5. Exit")
        
        choice = input("\nAction (1-5): ")

        if choice == "1":
            try:
                h = float(input("Enter Study Hours: "))
                g = float(input("Enter Grade (0-100): "))
                pm.add(h, g)
                print(">>> Saved!")
            except: print(">>> Error: Use numbers only.")

        elif choice == "2":
            x, y = pm.load_all()
            if not x:
                print(">>> No data found.")
                continue
            
            print("\nID | HOURS | GRADE")
            for i in range(len(x)):
                print(f"{i}  | {x[i]:<5} | {y[i]}")
            
            sub_choice = input("\nEnter ID to EDIT (or press Enter to go back): ")
            if sub_choice.strip():
                try:
                    idx = int(sub_choice)
                    nh = float(input("New Hours: "))
                    ng = float(input("New Grade: "))
                    if pm.modify(idx, nh, ng):
                        print(">>> Updated successfully!")
                    else:
                        print(">>> Invalid ID.")
                except: print(">>> Update failed. Invalid input.")

        elif choice == "3":
            if not pm.ai.trained:
                print(">>> AI Error: Add at least 2 records first.")
            else:
                try:
                    h = float(input("Study hours to predict: "))
                    result = pm.ai.predict(h)
                    print(f"\n[ AI PREDICTION: {result:.2f}% ]")
                except: print(">>> Error: Invalid input.")

        elif choice == "4":
            if input("Type 'yes' to delete all: ") == "yes":
                pm.clear()
                print(">>> Database cleared.")

        elif choice == "5":
            break

if __name__ == "__main__":
    main()