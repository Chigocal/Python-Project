from turtle import Screen, Turtle
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import os
import time
import winsound
import random

class Game:
    def __init__(self):
        self.screen = Screen()
        self.setup_screen()
        self.show_menus()
        
        if not self.mode:  # User cancelled
            self.screen.bye()
            return
            
        self.init_game()
        self.run_game()
    
    def setup_screen(self):
        """Setup the game screen"""
        self.screen.setup(width=800, height=800)
        self.screen.bgcolor("black")
        self.screen.title("Snake Pro - Professional Edition")
        self.screen.tracer(0)
        
        # Draw subtle boundary
        self.draw_game_boundary()
    
    def draw_game_boundary(self):
        """Draw a subtle boundary around the game area"""
        boundary = Turtle()
        boundary.hideturtle()
        boundary.penup()
        boundary.color("#333333")
        boundary.pensize(1)
        boundary.goto(-380, -380)
        boundary.pendown()
        for _ in range(4):
            boundary.forward(760)
            boundary.left(90)
    
    def show_menus(self):
        """Show game mode and difficulty selection menus"""
        # Load high score for display
        high_score = 0
        try:
            hs_path = os.path.join(os.path.dirname(__file__), "high_score.txt")
            if os.path.exists(hs_path):
                with open(hs_path, "r") as f:
                    high_score = int(f.read().strip() or 0)
        except:
            pass

        # Game mode selection
        # Force focus to make sure input is active
        try:
            if self.screen._root:
                self.screen._root.update()
                self.screen._root.focus_force()
        except:
            pass

        mode_input = self.screen.textinput(
            title=f"Snake Pro - High Score: {high_score}",
            prompt="Choose mode:\n1. Wall Mode (die on walls)\n2. Free Mode (wrap around)\n3. Time Attack (60 seconds)\n\nEnter 1, 2, or 3 (Cancel to exit):"
        )
        
        if not mode_input:
            self.mode = None
            self.difficulty = None
            return
            
        if mode_input == "1":
            self.mode = "wall"
        elif mode_input == "2":
            self.mode = "free"
        elif mode_input == "3":
            self.mode = "time_attack"
        else:
            self.mode = "free"  # default
        
        # Difficulty selection
        # Ensure window is active and events are processed so next dialog gets focus
        try:
            if self.screen._root:
                self.screen._root.update()
                time.sleep(0.1)  # Small delay to let window manager catch up
                self.screen._root.focus_force()
        except:
            pass

        difficulty_input = self.screen.textinput(
            title="Select Difficulty",
            prompt="Choose difficulty:\n1. Easy (Slow)\n2. Normal (Medium)\n3. Hard (Fast)\n\nEnter 1, 2, or 3:"
        )
        
        if difficulty_input == "1":
            self.difficulty = "easy"
        elif difficulty_input == "2":
            self.difficulty = "normal"
        elif difficulty_input == "3":
            self.difficulty = "hard"
        else:
            self.difficulty = "normal"  # default
    
    def init_game(self):
        """Initialize game objects"""
        # Set game speed based on difficulty
        self.game_speed = {"easy": 0.15, "normal": 0.1, "hard": 0.07}[self.difficulty]
        
        # Initialize game objects
        self.snake = Snake(self.difficulty)
        self.food = Food(self.difficulty)
        self.scoreboard = Scoreboard(self.mode, self.difficulty)
        
        # Game state variables
        self.game_is_on = True
        self.is_paused = False
        self.special_food = None
        self.special_food_timer = 0
        
        # Special food colors
        self.special_food_colors = {
            "easy": ["gold", "cyan", "magenta"],
            "normal": ["#FFD700", "#00FFFF", "#FF00FF"],
            "hard": ["#FF4500", "#00CED1", "#DA70D6"]
        }
        
        # Exit flag
        self.is_quitting = False
        
        # Setup controls
        self.setup_controls()
        
        # Start time attack countdown if needed
        if self.mode == "time_attack":
            self.start_time_attack()
    
    def setup_controls(self):
        """Setup keyboard controls including pause and restart"""
        self.screen.listen()
        
        # Helper for safe callbacks
        def make_safe(func):
            def wrapper():
                if self.game_is_on and not self.is_paused and not self.is_quitting:
                    try:
                        func()
                    except:
                        pass
            return wrapper

        # Movement controls
        self.screen.onkey(make_safe(self.snake.up), "Up")
        self.screen.onkey(make_safe(self.snake.down), "Down")
        self.screen.onkey(make_safe(self.snake.left), "Left")
        self.screen.onkey(make_safe(self.snake.right), "Right")
        self.screen.onkey(make_safe(self.snake.up), "w")
        self.screen.onkey(make_safe(self.snake.down), "s")
        self.screen.onkey(make_safe(self.snake.left), "a")
        self.screen.onkey(make_safe(self.snake.right), "d")
        self.screen.onkey(make_safe(self.snake.up_left), "q")
        self.screen.onkey(make_safe(self.snake.up_right), "e")
        self.screen.onkey(make_safe(self.snake.down_left), "z")
        self.screen.onkey(make_safe(self.snake.down_right), "c")
        
        # Game controls - strict safety not needed for these but good practice
        self.screen.onkey(self.toggle_pause, "p")
        self.screen.onkey(self.toggle_pause, "P")
        self.screen.onkey(self.restart_game, "r")
        self.screen.onkey(self.restart_game, "R")
        self.screen.onkey(self.quit_game, "Escape")
    
    def start_time_attack(self):
        """Start time attack countdown"""
        def countdown():
            if self.game_is_on and not self.is_paused and not self.is_quitting:
                self.scoreboard.time_left -= 1
                self.scoreboard.update_scoreboard()
                if self.scoreboard.time_left <= 10 and self.scoreboard.time_left > 0:
                    self.scoreboard.color("red" if self.scoreboard.time_left % 2 == 0 else "white")
                    self.scoreboard.update_scoreboard()
                if self.scoreboard.time_left > 0:
                    self.screen.ontimer(countdown, 1000)
                else:
                    self.game_is_on = False
                    self.scoreboard.game_over()
        countdown()
    
    def toggle_pause(self):
        """Toggle pause state"""
        if not self.game_is_on:
            return
            
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            # Show pause message
            self.show_pause_message()
            winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS | winsound.SND_ASYNC)
        else:
            # Hide pause message
            self.hide_pause_message()
            winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
    
    def show_pause_message(self):
        """Display pause message"""
        self.pause_turtle = Turtle()
        self.pause_turtle.hideturtle()
        self.pause_turtle.penup()
        self.pause_turtle.color("gold")
        self.pause_turtle.goto(0, 0)
        self.pause_turtle.write("PAUSED", align="center", font=("Arial", 48, "bold"))
        
        # Show pause instructions
        self.pause_turtle.goto(0, -60)
        self.pause_turtle.color("white")
        self.pause_turtle.write("Press P to resume", align="center", font=("Arial", 20, "normal"))
        
        self.pause_turtle.goto(0, -100)
        self.pause_turtle.write("Press R to restart", align="center", font=("Arial", 18, "normal"))
        
        self.pause_turtle.goto(0, -140)
        self.pause_turtle.write("ESC to quit", align="center", font=("Arial", 16, "normal"))
    
    def hide_pause_message(self):
        """Hide pause message"""
        if hasattr(self, 'pause_turtle'):
            self.pause_turtle.clear()
            self.pause_turtle = None
    
    def restart_game(self):
        """Restart the game"""
        if hasattr(self, 'pause_turtle'):
            self.pause_turtle.clear()
        
        # Clear the screen
        self.screen.clear()
        self.screen.bgcolor("black")
        self.screen.tracer(0)
        
        # Draw boundary again
        self.draw_game_boundary()
        
        # Re-initialize game
        self.init_game()
        
        # Start game loop
        self.run_game()
    
    def quit_game(self):
        """Quit the game"""
        self.game_is_on = False
        self.is_quitting = True
        self.screen.bye()
    
    def run_game(self):
        """Main game loop"""
        while self.game_is_on:
            if not self.is_paused:
                try:
                    self.screen.update()
                except:
                    break
                    
                if self.is_quitting:
                    break
                    
                time.sleep(self.game_speed)
                
                # Move snake
                self.snake.move()
                
                # Update special food
                self.update_special_food()
                
                # Check collisions
                self.check_collisions()
            
            self.screen.update()
        
        # Game over - wait for click or restart
        if not self.is_quitting:
            self.game_over()
    
    def update_special_food(self):
        """Handle special food spawning and timing"""
        if self.special_food_timer > 0:
            self.special_food_timer -= 1
            if self.special_food_timer == 0 and self.special_food:
                self.special_food.hideturtle()
                self.special_food = None
        
        # Spawn special food randomly (10% chance)
        if not self.special_food and random.random() < 0.1:
            self.special_food = Turtle()
            self.special_food.shape("triangle")
            self.special_food.color(random.choice(self.special_food_colors[self.difficulty]))
            self.special_food.penup()
            self.special_food.shapesize(1.0, 1.0)
            random_x = random.randint(-370, 370)
            random_y = random.randint(-370, 370)
            self.special_food.goto(random_x, random_y)
            self.special_food_timer = 100  # Lasts for 100 game cycles
    
    def check_collisions(self):
        """Handle all collision types"""
        # Regular food collision
        if self.snake.head.distance(self.food) < 15:
            self.handle_food_collision()
        
        # Special food collision
        if self.special_food and self.snake.head.distance(self.special_food) < 15:
            self.handle_special_food_collision()
        
        # Wall collision
        self.handle_wall_collision()
        
        # Self collision
        self.handle_self_collision()
    
    def handle_food_collision(self):
        """Handle regular food collection"""
        self.food.refresh()
        self.snake.extend()
        self.scoreboard.increase_score()
        winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
        
        # Speed up game gradually
        speed_multiplier = {"easy": 0.98, "normal": 0.96, "hard": 0.94}[self.difficulty]
        if self.game_speed > 0.03:
            self.game_speed *= speed_multiplier
    
    def handle_special_food_collision(self):
        """Handle special food collection"""
        self.special_food.hideturtle()
        self.special_food = None
        self.special_food_timer = 0
        
        # Bonus points based on difficulty
        bonus_points = {"easy": 3, "normal": 5, "hard": 8}[self.difficulty]
        self.scoreboard.increase_score(bonus_points)
        winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS | winsound.SND_ASYNC)
        
        # Speed boost
        self.game_speed *= 0.9
    
    def handle_wall_collision(self):
        """Handle wall collisions based on mode"""
        x, y = self.snake.head.xcor(), self.snake.head.ycor()
        
        if x > 380 or x < -380 or y > 380 or y < -380:
            if self.mode == "wall":
                self.game_is_on = False
                self.scoreboard.game_over()
            else:
                # Wrap around with sound
                winsound.PlaySound("SystemQuestion", winsound.SND_ALIAS | winsound.SND_ASYNC)
                if x > 380:
                    self.snake.head.setx(-380)
                elif x < -380:
                    self.snake.head.setx(380)
                elif y > 380:
                    self.snake.head.sety(-380)
                elif y < -380:
                    self.snake.head.sety(380)
    
    def handle_self_collision(self):
        """Handle collision with own tail"""
        for segment in self.snake.segments[1:]:
            if self.snake.head.distance(segment) < 10:
                self.game_is_on = False
                self.scoreboard.game_over()
                winsound.PlaySound("SystemHand", winsound.SND_ALIAS | winsound.SND_ASYNC)
    
    def game_over(self):
        """Handle game over state"""
        # Show restart option
        restart_turtle = Turtle()
        restart_turtle.hideturtle()
        restart_turtle.penup()
        restart_turtle.color("white")
        
        restart_turtle.goto(0, -200)
        restart_turtle.write("Press R to restart", align="center", font=("Arial", 20, "bold"))
        
        restart_turtle.goto(0, -240)
        restart_turtle.write("ESC to quit", align="center", font=("Arial", 16, "normal"))
        
        # Wait for restart or quit
        self.screen.onkey(self.restart_game, "r")
        self.screen.onkey(self.restart_game, "R")
        self.screen.onkey(self.quit_game, "Escape")
        
        # Keep listening
        self.screen.listen()
        
        # Wait for action
        self.screen.mainloop()

def main():
    game = Game()

if __name__ == "__main__":
    main()