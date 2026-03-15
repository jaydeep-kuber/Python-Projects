import json

class gameEngine():
    def __init__(self):
        self.data = self.loadData("./data.json")
        self.analytical = 0
        self.social = 0
        self.adventurous = 0
        self.thoughtful = 0

    def loadData(self, filepath: str) -> dict:
        with open(filepath, 'r') as file:
            data = json.load(file)
        return data

    def welcomeUserScreen(self):

        print("\n" + "=" * 55)
        print("🧠  PSYCHO-PROFILE TERMINAL GAME")
        print("=" * 55)

        print("In this game you will answer a few simple questions.There are no right or wrong answers. \n Your choices will help reveal hidden patterns in your thinking and personality.\n By the end of the game, the system will analyze your responses and predict your psychological type.")

        print("-" * 55)
        print("GAME RULES")
        print("-" * 55)

        print("1. Answer honestly\n2. Choose the option number (1-4)\n3. Do not overthink your answers\n4. Trust your instincts")

        print("=" * 55)

        input("Press ENTER to start your psychological analysis... 🚀")

        print("\nInitializing personality engine...")
        print("Analyzing cognitive patterns...\n")
        
    def continue_game(self, current_question):
        questions = self.data["questions"]
        total_questions = len(questions)

        for question in range(current_question, total_questions):
            print("-" * 55)
            print(f"Q{question + 1}: {questions[question]['question']}")
            print("-" * 55)
            print(f"[a] {questions[question]['options']['a']}")
            print(f"[b] {questions[question]['options']['b']}")
            print(f"[c] {questions[question]['options']['c']}")
            print(f"[d] {questions[question]['options']['d']}")
            print("")
            answer = input("Enter your answer (a/b/c/d): ").lower()
            if answer == "a":
                self.analytical += 1
            elif answer == "b":
                self.social += 1
            elif answer == "c":
                self.adventurous += 1
            elif answer == "d":
                self.thoughtful += 1
            else:
                print("\n" + "-" * 55)
                print("\nInvalid answer. Now you have three options")
                print("\n" + "-" * 55)
                print("")
                print("[1] Continue the game")
                print("[2] Start over")
                print("[3] Quit the game")
                play = input("What is in your mind? (1/2/3): ").lower()
                while play != "1" and play != "2" and play != "3":
                    print("\nYou made an invalid choice.")
                    play = input("What is in your mind? (1/2/3): ").lower()
                if play == "1":
                    self.continue_game(question)
                    self.stopGame()
                elif play == "2":
                    self.startGame()
                elif play == "3":
                    self.stopGame()
        self.evaluate_algo()
        self.stopGame()

    def core(self):
        """
        This function displays the question and options to the user and returns the user's answer
        """
        # Get the questions as a list from the data
        questions = self.data["questions"]
        total_questions = len(questions)
        current_question = 0
        while current_question < total_questions:
            question = questions[current_question]
            print("-" * 55)
            print(f"Q{current_question + 1}: {question['question']}")
            print("-" * 55)
            print(f"[a] {question['options']['a']}")
            print(f"[b] {question['options']['b']}")
            print(f"[c] {question['options']['c']}")
            print(f"[d] {question['options']['d']}")
            print("")
            answer = input("Enter your answer (a/b/c/d): ").lower()
            if answer == "a":
                self.analytical += 1
            elif answer == "b":
                self.social += 1
            elif answer == "c":
                self.adventurous += 1
            elif answer == "d":
                self.thoughtful += 1
            else:
                print("\n" + "-" * 55)
                print("\nInvalid answer. Now you have three options")
                print("\n" + "-" * 55)
                print("[1] Continue the game")
                print("[2] Start over")
                print("[3] Quit the game")
                print("")
                play = input("What is in your mind? (1/2/3): ").lower()
                while play != "1" and play != "2" and play != "3":
                    print("\nYou made an invalid choice.")
                    play = input("What is in your mind? (1/2/3): ").lower()
                if play == "1":
                    self.continue_game(current_question)
                    self.displayResult()
                    self.stopGame()
                elif play == "2":
                    self.startGame()
                elif play == "3":
                    self.stopGame()
            current_question += 1
        self.evaluate_algo()
        self.stopGame()

    def displayResult(self):
        evaluations = [self.analytical, self.social, self.adventurous, self.thoughtful]
        max_eval = max(evaluations)

        if max_eval == self.analytical:
            print("You are an Analytical")
        elif max_eval == self.social:
            print("You are a Social")
        elif max_eval == self.adventurous:
            print("You are an Adventurous")
        elif max_eval == self.thoughtful:
            print("You are a Thoughtful")

    def startGame(self):
        # self.welcomeUserScreen()
        self.core()

    def stopGame(self):
        quit()
    
    def evaluate_algo(self):
        questions = self.data["questions"]
        base_score = len(questions)
        evaluations = [self.analytical, self.social, self.adventurous, self.thoughtful]
        final_eval = []
        for score in evaluations:
            percentage = (score / base_score) * 100
            final_eval.append(percentage)
        print("\n" + "=" * 55)
        print("🧠  PSYCHO-PROFILE GAME EVALUATION")
        print("=" * 55)
        print(final_eval)
        

def main():
    game = gameEngine()
    game.startGame()

if __name__ == "__main__":
    main()

