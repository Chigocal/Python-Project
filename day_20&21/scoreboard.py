from turtle import Turtle
import os

class Scoreboard(Turtle):
    def __init__(self, mode="free", difficulty="normal"):
        super().__init__()
        self.score = 0
        self.high_score_file = os.path.join(os.path.dirname(__file__), "high_score.txt")
        self.high_score = self.load_high_score()
        self.mode = mode
        self.difficulty = difficulty
        self.time_left = 60 if mode == "time_attack" else 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()
    
    def load_high_score(self):
        """Load high score from file"""
        try:
            if os.path.exists(self.high_score_file):
                with open(self.high_score_file, "r") as f:
                    content = f.read().strip()
                    return int(content) if content else 0
        except:
            pass
        return 0
    
    def save_high_score(self):
        """Save high score to file"""
        try:
            with open(self.high_score_file, "w") as f:
                f.write(str(self.high_score))
        except:
            pass
    
    def update_scoreboard(self):
        """Update the scoreboard display"""
        self.clear()
        
        # Top bar with all information
        y_position = 360
        
        # Left side: Difficulty
        self.goto(-350, y_position)
        difficulty_color = {
            "easy": "#4CAF50",
            "normal": "#2196F3", 
            "hard": "#FF5722"
        }.get(self.difficulty, "white")
        
        self.color(difficulty_color)
        self.write(f"{self.difficulty.upper()}", 
                  align="left", font=("Arial", 16, "bold"))
        
        # Center: Score and Mode
        self.goto(0, y_position)
        self.color("white")
        
        if self.mode == "time_attack":
            # Red color for low time warning
            time_color = "red" if self.time_left <= 10 else "white"
            self.color(time_color)
            self.write(f"Score: {self.score} | Time: {self.time_left}s", 
                      align="center", font=("Arial", 18, "normal"))
        else:
            mode_text = {
                "wall": "Wall Mode",
                "free": "Free Mode",
                "time_attack": "Time Attack"
            }.get(self.mode, "Free Mode")
            
            self.write(f"Score: {self.score} | {mode_text}", 
                      align="center", font=("Arial", 18, "bold"))
        
        # Right side: High Score
        self.goto(350, y_position)
        self.color("gold")
        self.write(f"High: {self.high_score}", 
                  align="right", font=("Arial", 16, "normal"))
    
    def increase_score(self, points=1):
        """Increase the score by specified points"""
        self.score += points
        
        # Higher scores on harder difficulties
        if self.difficulty == "hard":
            self.score += 1  # Extra point for hard mode
        
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        
        self.update_scoreboard()
    
    def game_over(self):
        """Display game over message with statistics"""
        self.clear()
        
        # Game Over text
        self.goto(0, 50)
        self.color("red")
        self.write("GAME OVER", align="center", font=("Arial", 48, "bold"))
        
        # Final score
        self.goto(0, -20)
        self.color("white")
        self.write(f"Final Score: {self.score}", align="center", font=("Arial", 24, "normal"))
        
        # Difficulty info
        self.goto(0, -60)
        difficulty_color = {
            "easy": "#4CAF50",
            "normal": "#2196F3",
            "hard": "#FF5722"
        }.get(self.difficulty, "white")
        
        self.color(difficulty_color)
        self.write(f"Difficulty: {self.difficulty.upper()}", 
                  align="center", font=("Arial", 20, "bold"))
        
        # Mode info
        self.goto(0, -100)
        self.color("white")
        mode_text = {
            "wall": "Wall Mode",
            "free": "Free Mode",
            "time_attack": "Time Attack"
        }.get(self.mode, "Free Mode")
        self.write(f"Mode: {mode_text}", align="center", font=("Arial", 18, "normal"))
        
        # High score achievement
        if self.score == self.high_score:
            self.goto(0, -150)
            self.color("gold")
            self.write("NEW HIGH SCORE!", align="center", font=("Arial", 28, "bold"))