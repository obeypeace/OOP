from typing import List

class Question:
    def __init__(self, prompt: str, answer: str):
        self.prompt = prompt
        self.answer = answer

class Player:
    def __init__(self, name: str):
        self.name = name
        self.score = 0

    def __str__(self):
        return self.name  # for display purposes

# Sample question config
questions = [
    Question("What is the capital of France? ", "Paris"),
    Question("Who is the president of Africa? ", "Jesus"),
    Question("What is a bird? ", "Animal")
]

class Quiz:
    def __init__(self, questions: List[Question]):
        self.questions = questions
        self.players: List[Player] = []
        self.result = {}  # To store {Player: score}

    def add_players(self, player: Player):
        self.players.append(player)

    def ask_questions(self):
        for player in self.players:
            score = 0
            print(f"\n{player.name}'s turn:")
            for question in self.questions:
                answer = input(question.prompt + " ")
                if answer.strip().lower() == question.answer.lower():
                    score += 1
            player.score = score
            self.result[player.name] = score  # key by name for simplicity
            print(f"{player.name} scored {score} point(s).")

    def show_winner(self):
        max_score = max(self.result.values())
        winners = [name for name, score in self.result.items() if score == max_score]
        return winners, max_score

# Setup and run
quiz = Quiz(questions)

quiz.add_players(Player("Alice"))
quiz.add_players(Player("Tom"))

quiz.ask_questions()

winners, max_score = quiz.show_winner()
print("\n Winner is ---- :")
for winner in winners:
    print(f"{winner} with {max_score} point(s)!")
    
    
