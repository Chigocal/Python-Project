from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
UP_RIGHT = 45
UP_LEFT = 135
DOWN_LEFT = 225
DOWN_RIGHT = 315

class Snake:
    def __init__(self, difficulty="normal"):
        self.segments = []
        self.difficulty = difficulty
        self.colors = self.get_snake_colors(difficulty)
        self.create_snake()
        self.head = self.segments[0]
        self.direction = RIGHT
    
    def get_snake_colors(self, difficulty):
        """Get snake colors based on difficulty"""
        if difficulty == "easy":
            return ["#4CAF50", "#8BC34A", "#CDDC39"]  # Green shades
        elif difficulty == "hard":
            return ["#FF5722", "#FF9800", "#FFC107"]  # Orange shades
        else:  # normal
            return ["#2196F3", "#03A9F4", "#00BCD4"]  # Blue shades
    
    def create_snake(self):
        """Create snake with difficulty-based colors"""
        for i, position in enumerate(STARTING_POSITIONS):
            self.add_segment(position, i)
    
    def add_segment(self, position, index):
        """Add segment with appropriate color"""
        new_segment = Turtle("square")
        
        # Color based on position and difficulty
        color_index = min(index, len(self.colors) - 1)
        new_segment.color(self.colors[color_index])
        
        new_segment.penup()
        new_segment.goto(position)
        
        # Make head slightly larger
        if index == 0:
            new_segment.shapesize(1.1, 1.1)
        else:
            # Slightly vary body segment sizes for visual interest
            size = 0.95 + (index % 3) * 0.02
            new_segment.shapesize(size, size)
        
        self.segments.append(new_segment)
    
    def extend(self):
        """Add new segment to snake"""
        self.add_segment(self.segments[-1].position(), len(self.segments))
    
    def move(self):
        """Move the snake forward"""
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        
        self.head.setheading(self.direction)
        self.head.forward(MOVE_DISTANCE)
    
    # Direction methods
    def up(self):
        if self.direction != DOWN:
            self.direction = UP
    
    def down(self):
        if self.direction != UP:
            self.direction = DOWN
    
    def left(self):
        if self.direction != RIGHT:
            self.direction = LEFT
    
    def right(self):
        if self.direction != LEFT:
            self.direction = RIGHT
    
    def up_left(self):
        if self.direction != DOWN_RIGHT:
            self.direction = UP_LEFT
    
    def up_right(self):
        if self.direction != DOWN_LEFT:
            self.direction = UP_RIGHT
    
    def down_left(self):
        if self.direction != UP_RIGHT:
            self.direction = DOWN_LEFT
    
    def down_right(self):
        if self.direction != UP_LEFT:
            self.direction = DOWN_RIGHT