import tkinter as tk
import random
import heapq
import time
from tkinter import ttk, messagebox, font
import math

class MazeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("A* Maze Pathfinder Game")
        self.root.configure(bg="#1E293B")  # Dark blue background
        self.root.resizable(False, False)
        
        # Set custom fonts
        self.title_font = font.Font(family="Arial", size=18, weight="bold")
        self.label_font = font.Font(family="Arial", size=12, weight="bold")
        self.stat_font = font.Font(family="Courier", size=10, weight="bold")
        
        # Create main frame with game border
        self.game_border = tk.Frame(root, bg="#60A5FA", padx=3, pady=3)
        self.game_border.pack(padx=15, pady=15)
        
        # Main container with a thematic background
        self.main_frame = tk.Frame(self.game_border, bg="#1E293B", padx=15, pady=15)
        self.main_frame.pack()
        
        # Title with game-like styling
        self.title_frame = tk.Frame(self.main_frame, bg="#1E293B")
        self.title_frame.pack(fill=tk.X, pady=10)
        
        self.title_label = tk.Label(
            self.title_frame, 
            text="A* MAZE PATHFINDER", 
            font=self.title_font, 
            bg="#1E293B", 
            fg="#60A5FA",
            pady=10
        )
        self.title_label.pack()
        
        self.subtitle_label = tk.Label(
            self.title_frame,
            text="Find the optimal path through the maze!",
            font=("Arial", 11, "italic"),
            bg="#1E293B",
            fg="#94A3B8"
        )
        self.subtitle_label.pack(pady=5)
        
        # Create a bordered frame for the maze
        self.maze_container = tk.LabelFrame(
            self.main_frame, 
            text="MAZE ARENA", 
            font=self.label_font,
            bg="#0F172A", 
            fg="#60A5FA", 
            padx=15, 
            pady=15,
            relief=tk.RIDGE,
            bd=2
        )
        self.maze_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Grid size
        self.grid_size = 12
        self.cell_size = 40
        
        # Create canvas for maze
        self.canvas = tk.Canvas(
            self.maze_container, 
            width=self.grid_size * self.cell_size,
            height=self.grid_size * self.cell_size,
            bg="#F8FAFC",  # Light background for contrast
            highlightthickness=3,
            highlightbackground="#60A5FA"  # Bright blue border
        )
        self.canvas.pack(padx=5, pady=5)
        
        # Controls frame with game-like styling
        self.controls_frame = tk.LabelFrame(
            self.main_frame, 
            text="GAME CONTROLS", 
            font=self.label_font,
            bg="#0F172A", 
            fg="#60A5FA", 
            padx=15, 
            pady=15,
            relief=tk.RIDGE,
            bd=2
        )
        self.controls_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Button style
        style = ttk.Style()
        style.configure("Game.TButton", font=("Arial", 10, "bold"))
        style.configure("GameGreen.TButton", background="#10B981", font=("Arial", 10, "bold"))
        style.configure("GameBlue.TButton", background="#3B82F6", font=("Arial", 10, "bold"))
        
        # Buttons frame - top row
        self.buttons_frame1 = tk.Frame(self.controls_frame, bg="#0F172A")
        self.buttons_frame1.pack(fill=tk.X, pady=5)
        
        self.generate_btn = ttk.Button(
            self.buttons_frame1, 
            text="🎲 Generate New Maze", 
            command=self.generate_maze,
            style="GameBlue.TButton"
        )
        self.generate_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        self.solve_btn = ttk.Button(
            self.buttons_frame1, 
            text="🔍 Solve with A*", 
            command=self.solve_maze,
            style="GameGreen.TButton"
        )
        self.solve_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Buttons frame - bottom row
        self.buttons_frame2 = tk.Frame(self.controls_frame, bg="#0F172A")
        self.buttons_frame2.pack(fill=tk.X, pady=5)
        
        self.clear_btn = ttk.Button(
            self.buttons_frame2, 
            text="🗑️ Clear Paths", 
            command=self.clear_paths,
            style="Game.TButton"
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        self.toggle_diag_btn = ttk.Button(
            self.buttons_frame2, 
            text="⟀ Toggle Diagonal Paths", 
            command=self.toggle_diagonal,
            style="Game.TButton"
        )
        self.toggle_diag_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Game status display
        self.status_frame = tk.LabelFrame(
            self.main_frame, 
            text="GAME STATUS", 
            font=self.label_font,
            bg="#0F172A", 
            fg="#60A5FA", 
            padx=15, 
            pady=10,
            relief=tk.RIDGE,
            bd=2
        )
        self.status_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Stats container
        self.stats_container = tk.Frame(self.status_frame, bg="#0F172A")
        self.stats_container.pack(fill=tk.X, pady=5)
        
        # Left stats panel
        self.left_stats = tk.Frame(self.stats_container, bg="#0F172A")
        self.left_stats.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.status_label = tk.Label(
            self.left_stats, 
            text="Ready. Generate a maze to begin your adventure!", 
            font=self.stat_font,
            bg="#0F172A", 
            fg="#F8FAFC",
            justify=tk.LEFT,
            wraplength=300
        )
        self.status_label.pack(fill=tk.X, anchor="w")
        
        # Right stats panel
        self.right_stats = tk.Frame(self.stats_container, bg="#0F172A")
        self.right_stats.pack(side=tk.RIGHT)
        
        self.path_info_label = tk.Label(
            self.right_stats, 
            text="Paths Found: 0", 
            font=self.stat_font,
            bg="#0F172A", 
            fg="#F8FAFC",
            justify=tk.RIGHT
        )
        self.path_info_label.pack(anchor="e")
        
        # Path Legend frame with game-like styling
        self.legend_frame = tk.LabelFrame(
            self.main_frame,
            text="PATH LEGEND",
            font=self.label_font,
            bg="#0F172A",
            fg="#60A5FA",
            padx=15,
            pady=10,
            relief=tk.RIDGE,
            bd=2
        )
        self.legend_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.legend_canvas = tk.Canvas(
            self.legend_frame,
            width=self.grid_size * self.cell_size,
            height=35,
            bg="#0F172A",
            highlightthickness=0
        )
        self.legend_canvas.pack(fill=tk.X, pady=5)
        
        # Grid representation: 0 = empty, 1 = obstacle, 2 = start, 3 = end, 4+ = path
        self.grid = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        self.start_pos = None
        self.end_pos = None
        self.paths = []
        self.shortest_path = None
        self.allow_diagonal = True  # Enable diagonal paths by default
        self.current_path_color = 0
        
        # Enhanced path colors with better names
        self.path_colors = [
            {"color": "#10B981", "name": "SHORTEST PATH"},   # Green for shortest
            {"color": "#EF4444", "name": "Alternate Path 1"},  # Red
            {"color": "#8B5CF6", "name": "Alternate Path 2"},  # Purple
            {"color": "#3B82F6", "name": "Alternate Path 3"},  # Blue
            {"color": "#F59E0B", "name": "Alternate Path 4"}   # Yellow
        ]
        
        # Cell numbers display variables
        self.show_cell_numbers = True
        self.path_number_texts = []
        
        # Initialize the grid, legend, and generate a maze
        self.draw_grid()
        self.update_legend()
        self.generate_maze()
    
    def update_legend(self):
        """Update the legend with current path colors and game state information"""
        self.legend_canvas.delete("all")
        
        # Create legend items
        x_pos = 10
        y_pos = 20
        spacing = 120
        
        # Add legend for cells
        # Start point
        self.legend_canvas.create_rectangle(x_pos, y_pos-8, x_pos+16, y_pos+8, fill="#3B82F6", outline="#0F172A")
        self.legend_canvas.create_text(x_pos+25, y_pos, text="Start", fill="#F8FAFC", anchor="w")
        x_pos += spacing
        
        # End point
        self.legend_canvas.create_rectangle(x_pos, y_pos-8, x_pos+16, y_pos+8, fill="#EF4444", outline="#0F172A")
        self.legend_canvas.create_text(x_pos+25, y_pos, text="End", fill="#F8FAFC", anchor="w")
        x_pos += spacing
        
        # Obstacle
        self.legend_canvas.create_rectangle(x_pos, y_pos-8, x_pos+16, y_pos+8, fill="#1E293B", outline="#0F172A")
        self.legend_canvas.create_text(x_pos+25, y_pos, text="Wall", fill="#F8FAFC", anchor="w")
        x_pos += spacing
        
        # Show diagonal status with fancy text
        diag_status = "ENABLED ✓" if self.allow_diagonal else "DISABLED ✗"
        diag_color = "#10B981" if self.allow_diagonal else "#EF4444"
        self.legend_canvas.create_text(x_pos+25, y_pos, 
                                       text=f"Diagonal: {diag_status}", 
                                       fill=diag_color, anchor="w",
                                       font=("Arial", 10, "bold"))
    
    def toggle_diagonal(self):
        """Toggle diagonal movement option"""
        self.allow_diagonal = not self.allow_diagonal
        self.update_legend()
        message = "Diagonal movement enabled! More path options available." if self.allow_diagonal else "Diagonal movement disabled. Only vertical and horizontal moves allowed."
        self.status_label.config(text=message)
    
    def draw_grid(self):
        """Draw the grid lines on the canvas"""
        self.canvas.delete("grid_line")
        
        # Draw vertical grid lines
        for i in range(self.grid_size + 1):
            x = i * self.cell_size
            self.canvas.create_line(
                x, 0, x, self.grid_size * self.cell_size, 
                fill="#CBD5E1", width=1, tag="grid_line"
            )
        
        # Draw horizontal grid lines
        for i in range(self.grid_size + 1):
            y = i * self.cell_size
            self.canvas.create_line(
                0, y, self.grid_size * self.cell_size, y, 
                fill="#CBD5E1", width=1, tag="grid_line"
            )
    
    def generate_maze(self):
        """Generate a new random maze with start and end positions"""
        self.clear_canvas()
        self.grid = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        
        # Generate start position (first three rows, first three columns)
        start_row = random.randint(0, 2)
        start_col = random.randint(0, 2)
        self.start_pos = (start_row, start_col)
        self.grid[start_row][start_col] = 2
        
        # Generate end position (last three rows, last three columns)
        end_row = random.randint(self.grid_size - 3, self.grid_size - 1)
        end_col = random.randint(self.grid_size - 3, self.grid_size - 1)
        self.end_pos = (end_row, end_col)
        self.grid[end_row][end_col] = 3
        
        # Generate random obstacles (about 25-30% of grid)
        obstacles_count = int(random.uniform(0.25, 0.3) * self.grid_size * self.grid_size)
        cells = [(r, c) for r in range(self.grid_size) for c in range(self.grid_size) 
                if (r, c) != self.start_pos and (r, c) != self.end_pos]
        obstacle_cells = random.sample(cells, obstacles_count)
        
        for r, c in obstacle_cells:
            self.grid[r][c] = 1
        
        # Draw the maze
        self.draw_maze()
        self.path_info_label.config(text="Paths Found: 0")
        self.status_label.config(text="New maze generated! Click 'Solve with A*' to find the optimal path.")
    
    def draw_cell_number(self, r, c, number):
        """Draw a small number in the cell"""
        x = c * self.cell_size + self.cell_size // 2
        y = r * self.cell_size + self.cell_size // 2
        
        # Only add cell numbers if show_cell_numbers is True
        if self.show_cell_numbers:
            # Create background circle for better visibility
            circle_id = self.canvas.create_oval(
                x - 8, y - 8, x + 8, y + 8,
                fill="#F1F5F9",
                outline="#64748B",
                width=1,
                tags=("cell_number_bg",)
            )
            
            # Create text with cell number
            text_id = self.canvas.create_text(
                x, y, 
                text=str(number), 
                fill="#0F172A", 
                font=("Arial", 8, "bold"),
                tags=("cell_number",)
            )
            return text_id
        return None
    
    def draw_maze(self):
        """Draw the maze based on the grid data with enhanced visuals"""
        self.canvas.delete("cell", "cell_number", "cell_number_bg", "path_number")
        
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                x1 = c * self.cell_size + 2
                y1 = r * self.cell_size + 2
                x2 = (c + 1) * self.cell_size - 2
                y2 = (r + 1) * self.cell_size - 2
                
                cell_id = r * self.grid_size + c + 1  # Cell numbering (1-based)
                
                if self.grid[r][c] == 1:  # Obstacle
                    # Create wall with 3D effect
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill="#1E293B",
                        outline="#475569",
                        width=1,
                        tag="cell"
                    )
                    # No number for obstacles
                elif self.grid[r][c] == 2:  # Start
                    # Create start point with bright color and icon
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill="#3B82F6",
                        outline="#2563EB",
                        width=2,
                        tag="cell"
                    )
                    # Add "S" icon in the middle
                    self.canvas.create_text(
                        c * self.cell_size + self.cell_size // 2,
                        r * self.cell_size + self.cell_size // 2,
                        text="S",
                        fill="white",
                        font=("Arial", 14, "bold"),
                        tag="cell"
                    )
                    self.draw_cell_number(r, c, cell_id)
                elif self.grid[r][c] == 3:  # End
                    # Create end point with bright color and icon
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill="#EF4444",
                        outline="#DC2626",
                        width=2,
                        tag="cell"
                    )
                    # Add "E" icon in the middle
                    self.canvas.create_text(
                        c * self.cell_size + self.cell_size // 2,
                        r * self.cell_size + self.cell_size // 2,
                        text="E",
                        fill="white",
                        font=("Arial", 14, "bold"),
                        tag="cell"
                    )
                    self.draw_cell_number(r, c, cell_id)
                elif self.grid[r][c] >= 4:  # Path (colored differently for different paths)
                    path_idx = (self.grid[r][c] - 4) % len(self.path_colors)
                    
                    # Check if this cell is in the shortest path
                    is_shortest = False
                    if self.shortest_path and (r, c) in self.shortest_path[1:-1]:  # Skip start and end
                        is_shortest = True
                        # For shortest path cells, add a glowing effect
                        self.canvas.create_oval(
                            x1 + 5, y1 + 5, x2 - 5, y2 - 5,
                            fill="#10B981",  # Green center for shortest path
                            outline="#059669",
                            width=2,
                            tag="cell"
                        )
                    
                    # Create the cell with path color
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, 
                        fill=self.path_colors[path_idx]["color"], 
                        outline="#64748B",
                        width=1,
                        tag="cell"
                    )
                    
                    # Draw cell number
                    self.draw_cell_number(r, c, cell_id)
                else:
                    # Draw empty cell with subtle background
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill="#F8FAFC",
                        outline="#E2E8F0",
                        width=1,
                        tag="cell"
                    )
                    # Draw empty cell number
                    self.draw_cell_number(r, c, cell_id)
    
    def clear_canvas(self):
        """Clear the canvas and reset paths"""
        self.canvas.delete("cell", "cell_number", "cell_number_bg", "path_number")
        self.paths = []
        self.shortest_path = None
        self.current_path_color = 0
        self.path_number_texts = []
    
    def clear_paths(self):
        """Clear only the paths but keep the maze structure"""
        # Clear the path number labels
        self.canvas.delete("path_number")
        self.path_number_texts = []
        
        # Reset the grid cells that represent paths
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                if self.grid[r][c] >= 4:
                    self.grid[r][c] = 0
        
        self.paths = []
        self.shortest_path = None
        self.current_path_color = 0
        self.draw_maze()
        self.path_info_label.config(text="Paths Found: 0")
        self.status_label.config(text="Paths cleared! Maze structure preserved. Ready for a new solution.")
    
    def is_valid_position(self, pos):
        """Check if the given position is valid and not an obstacle"""
        r, c = pos
        if 0 <= r < self.grid_size and 0 <= c < self.grid_size and self.grid[r][c] != 1:
            return True
        return False
    
    def get_neighbors(self, pos):
        """Get valid neighbors of a position"""
        r, c = pos
        neighbors = [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]  # Down, Up, Right, Left
        
        # Add diagonal neighbors if allowed
        if self.allow_diagonal:
            diagonals = [(r+1, c+1), (r+1, c-1), (r-1, c+1), (r-1, c-1)]
            neighbors.extend(diagonals)
        
        return [n for n in neighbors if self.is_valid_position(n)]
    
    def manhattan_distance(self, pos1, pos2):
        """Calculate Manhattan distance between two positions"""
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def euclidean_distance(self, pos1, pos2):
        """Calculate Euclidean distance between two positions"""
        return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
    
    def get_movement_cost(self, current, neighbor):
        """Calculate movement cost between adjacent cells"""
        # Diagonal movement costs sqrt(2) ~ 1.4, horizontal/vertical costs 1
        if abs(current[0] - neighbor[0]) + abs(current[1] - neighbor[1]) == 2:
            return 1.4  # Diagonal movement
        return 1.0  # Horizontal or vertical movement
    
    def astar_algorithm(self, start, end):
        """A* algorithm implementation using appropriate distance heuristic"""
        open_set = []  # Priority queue of positions to explore
        heapq.heappush(open_set, (0, start))
        
        came_from = {}  # Keep track of the path
        g_score = {start: 0}  # Cost from start to current position
        
        # Choose heuristic based on whether diagonal movement is allowed
        if self.allow_diagonal:
            # With diagonal movement, Euclidean distance is more appropriate
            f_score = {start: self.euclidean_distance(start, end)}
        else:
            # Without diagonal movement, Manhattan distance is more appropriate
            f_score = {start: self.manhattan_distance(start, end)}
        
        open_set_hash = {start}  # To check if a position is in the open set
        
        while open_set:
            _, current = heapq.heappop(open_set)
            open_set_hash.remove(current)
            
            if current == end:
                # Reconstruct and return the path
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                path.reverse()
                return path
            
            for neighbor in self.get_neighbors(current):
                # Use appropriate movement cost
                movement_cost = self.get_movement_cost(current, neighbor)
                tentative_g_score = g_score[current] + movement_cost
                
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    # This path to neighbor is better than any previous one
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    
                    if self.allow_diagonal:
                        h_score = self.euclidean_distance(neighbor, end)
                    else:
                        h_score = self.manhattan_distance(neighbor, end)
                    
                    f_score[neighbor] = tentative_g_score + h_score
                    
                    if neighbor not in open_set_hash:
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))
                        open_set_hash.add(neighbor)
        
        # No path found
        return None
    
    def find_all_paths(self, start, end, max_paths=5):
        """Find multiple paths using A* with slight variations"""
        paths = []
        original_grid = [row[:] for row in self.grid]
        
        # First get the main path
        main_path = self.astar_algorithm(start, end)
        if main_path:
            paths.append(main_path)
            
            # Block some cells from the main path to find alternative paths
            for i in range(1, max_paths):
                # Create a temporary grid
                temp_grid = [row[:] for row in original_grid]
                
                # Block some random cells from previous paths to force finding new paths
                if paths:
                    # Skip start and end positions when blocking
                    cells_to_block = []
                    for path in paths:
                        path_without_endpoints = path[1:-1]  # Exclude start and end
                        if path_without_endpoints:
                            # Take a random subset of cells from the path to block
                            block_count = max(1, len(path_without_endpoints) // 3)
                            cells_to_block.extend(random.sample(path_without_endpoints, block_count))
                    
                    # Apply temporary blocks
                    for r, c in cells_to_block:
                        self.grid[r][c] = 1  # Mark as obstacle temporarily
                
                # Find a new path with the modified grid
                new_path = self.astar_algorithm(start, end)
                
                # Reset grid to original state
                self.grid = [row[:] for row in original_grid]
                
                if new_path and new_path not in paths:
                    paths.append(new_path)
        
        # Reset grid to original state
        self.grid = [row[:] for row in original_grid]
        return paths
    
    def color_path(self, path, path_idx):
        """Color a path in the grid with a specific color index"""
        # Skip start and end positions in the path
        for r, c in path[1:-1]:  # Skip first and last elements (start and end)
            self.grid[r][c] = 4 + path_idx  # 4+ indicates path cells with different indices
    
    def display_path_with_numbers(self, path):
        """Display step numbers on the shortest path"""
        # Clear previous path numbers
        self.canvas.delete("path_number")
        self.path_number_texts = []
        
        # Skip start (0) and end (last) positions when showing steps
        for i, (r, c) in enumerate(path):
            if i > 0 and i < len(path) - 1:  # Skip start and end
                x = c * self.cell_size + self.cell_size // 2
                y = r * self.cell_size + self.cell_size // 2
                
                # Create fancy circular background for step number
                circle_id = self.canvas.create_oval(
                    x - 14, y - 14, x + 14, y + 14,
                    fill="#0F172A",  # Dark background
                    outline="#F8FAFC",  # White border
                    width=2,
                    tags=("path_number",)
                )
                
                # Create text with step number
                text_id = self.canvas.create_text(
                    x, y,
                    text=str(i),
                    fill="#F8FAFC",  # White text
                    font=("Arial", 10, "bold"),
                    tags=("path_number",)
                )
                
                self.path_number_texts.append((circle_id, text_id))
    
    def solve_maze(self):
        """Solve the maze using A* algorithm and display paths"""
        if not self.start_pos or not self.end_pos:
            messagebox.showinfo("Error", "Please generate a maze first.")
            return
        
        self.clear_paths()
        self.status_label.config(text="Finding optimal paths using A* algorithm...")
        self.root.update()
        
        # Find multiple paths
        paths = self.find_all_paths(self.start_pos, self.end_pos, max_paths=5)
        
        if not paths:
            self.status_label.config(text="No path found! This maze has no solution.")
            self.path_info_label.config(text="Paths Found: 0")
            messagebox.showinfo("No Solution", "No path could be found between start and end points.\nTry generating a new maze.")
            return
        
        # Sort paths by length to identify the shortest
        paths.sort(key=len)
        self.paths = paths
        self.shortest_path = paths[0]
        
        # Display all paths with different colors
        for i, path in enumerate(paths):
            path_cost = len(path) - 1  # Steps count (cells - 1)
            
            # Calculate actual cost with diagonals if enabled
            if self.allow_diagonal:
                path_cost = 0
                for j in range(1, len(path)):
                    prev, curr = path[j-1], path[j]
                    path_cost += self.get_movement_cost(prev, curr)
                path_cost = round(path_cost, 1)  # Round to 1 decimal place
            
            # Color the path
            self.color_path(path, i)
            self.draw_maze()
            
            # Update the UI with animation effect
            self.root.update()
            time.sleep(0.3)  # Pause to show path being drawn
        
        # Show step numbers on the shortest path
        self.display_path_with_numbers(self.shortest_path)
        
        # Calculate shortest path length considering diagonal costs
        shortest_path_cost = len(self.shortest_path) - 1
        if self.allow_diagonal:
            shortest_path_cost = 0
            for j in range(1, len(self.shortest_path)):
                prev, curr = self.shortest_path[j-1], self.shortest_path[j]
                shortest_path_cost += self.get_movement_cost(prev, curr)
            shortest_path_cost = round(shortest_path_cost, 1)
        
        # Create detailed path information with cell numbers
        path_numbers = []
        for r, c in self.shortest_path:
            cell_id = r * self.grid_size + c + 1  # Cell numbering (1-based)
            path_numbers.append(str(cell_id))
        
        path_sequence = " → ".join(path_numbers)
        
        # Update status with vibrant styling
        self.status_label.config(
            text=f"SHORTEST PATH FOUND: {shortest_path_cost} steps\nPath sequence: {path_sequence}"
        )
        self.path_info_label.config(text=f"Paths Found: {len(paths)}")
        
        # Create legend for paths with lengths
        self.update_legend()
        
        # Create a more detailed and game-like result display
        result_title = "🎮 PATH ANALYSIS RESULTS 🎮"
        info_text = f"{result_title}\n" + "=" * len(result_title) + "\n\n"
        info_text += f"Found {len(paths)} possible path(s)!\n\n"
        
        # Add special formatting for the shortest path
        info_text += "🏆 SHORTEST PATH DETAILS 🏆\n"
        info_text += f"Steps: {shortest_path_cost}\n"
        info_text += f"Cell sequence: {path_sequence}\n\n"
        
        # Add info about all paths with their colors
        info_text += "ALL DISCOVERED PATHS:\n"
        info_text += "-------------------\n"
        for i, path in enumerate(paths):
            path_cost = len(path) - 1
            if self.allow_diagonal:
                path_cost = 0
                for j in range(1, len(path)):
                    prev, curr = path[j-1], path[j]
                    path_cost += self.get_movement_cost(prev, curr)
                path_cost = round(path_cost, 1)
            
            # Create path cell sequence
            path_cells = []
            for r, c in path:
                cell_id = r * self.grid_size + c + 1
                path_cells.append(str(cell_id))
            
            # Format appropriately
            if i == 0:
                info_text += f"★ {self.path_colors[i]['name']}: {path_cost} steps\n"
                info_text += f"   Cells: {' → '.join(path_cells)}\n\n"
            else:
                info_text += f"• {self.path_colors[i]['name']}: {path_cost} steps\n"
                info_text += f"   Cells: {' → '.join(path_cells)}\n\n"
        
        # Add note about diagonal movement
        if self.allow_diagonal:
            info_text += "Note: Diagonal movement is enabled, allowing for diagonal steps between cells.\n"
            info_text += "Each diagonal move costs 1.4 steps (√2) instead of 1.0 step for horizontal/vertical moves."
        else:
            info_text += "Note: Diagonal movement is disabled, only horizontal and vertical steps are allowed."
            
        # Show detailed results in a message box
        messagebox.showinfo("A* Path Analysis", info_text)


# Add additional visualization methods to enhance the game experience
class EnhancedMazeGame(MazeGame):
    def __init__(self, root):
        super().__init__(root)
        
        # Add difficulty selector
        self.difficulty_frame = tk.Frame(self.controls_frame, bg="#0F172A")
        self.difficulty_frame.pack(fill=tk.X, pady=5)
        
        self.difficulty_label = tk.Label(
            self.difficulty_frame,
            text="Maze Difficulty:",
            font=("Arial", 10, "bold"),
            bg="#0F172A",
            fg="#F8FAFC"
        )
        self.difficulty_label.pack(side=tk.LEFT, padx=5)
        
        self.difficulty_var = tk.StringVar(value="Medium")
        difficulty_options = ["Easy", "Medium", "Hard", "Expert"]
        
        self.difficulty_menu = ttk.Combobox(
            self.difficulty_frame,
            textvariable=self.difficulty_var,
            values=difficulty_options,
            state="readonly",
            width=10
        )
        self.difficulty_menu.pack(side=tk.LEFT, padx=5)
        self.difficulty_menu.bind("<<ComboboxSelected>>", self.update_difficulty)
        
        # Add show/hide cell numbers option
        self.show_numbers_var = tk.BooleanVar(value=True)
        self.show_numbers_check = ttk.Checkbutton(
            self.difficulty_frame,
            text="Show Cell Numbers",
            variable=self.show_numbers_var,
            command=self.toggle_cell_numbers,
            style="Game.TCheckbutton"
        )
        self.show_numbers_check.pack(side=tk.RIGHT, padx=5)
        
        # Configure checkbutton style
        style = ttk.Style()
        style.configure("Game.TCheckbutton", 
                      background="#0F172A", 
                      foreground="#F8FAFC",
                      font=("Arial", 10))
        
        # Add a stats display
        self.stats_display_frame = tk.Frame(self.right_stats, bg="#0F172A")
        self.stats_display_frame.pack(anchor="e", pady=5)
        
        self.maze_size_label = tk.Label(
            self.stats_display_frame,
            text=f"Grid Size: {self.grid_size}x{self.grid_size}",
            font=self.stat_font,
            bg="#0F172A",
            fg="#F8FAFC",
            justify=tk.RIGHT
        )
        self.maze_size_label.pack(anchor="e")
    
    def update_difficulty(self, event=None):
        """Update maze difficulty based on selection"""
        difficulty = self.difficulty_var.get()
        
        obstacle_percentages = {
            "Easy": (0.15, 0.2),
            "Medium": (0.25, 0.3),
            "Hard": (0.3, 0.4),
            "Expert": (0.4, 0.45)
        }
        
        # Store the current obstacle percentage range for generating mazes
        self.obstacle_range = obstacle_percentages[difficulty]
        
        self.status_label.config(text=f"Difficulty set to {difficulty}. Generate a new maze to apply.")
    
    def toggle_cell_numbers(self):
        """Toggle visibility of cell numbers"""
        self.show_cell_numbers = self.show_numbers_var.get()
        self.draw_maze()  # Redraw the maze with or without numbers
    
    def generate_maze(self):
        """Override to support different difficulty levels"""
        self.clear_canvas()
        self.grid = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        
        # Generate start position (first four rows or columns)
        start_row = random.randint(0, min(3, self.grid_size - 1))
        start_col = random.randint(0, min(3, self.grid_size - 1))
        self.start_pos = (start_row, start_col)
        self.grid[start_row][start_col] = 2
        
        # Generate end position (last four rows or columns)
        end_row = random.randint(max(0, self.grid_size - 4), self.grid_size - 1)
        end_col = random.randint(max(0, self.grid_size - 4), self.grid_size - 1)
        self.end_pos = (end_row, end_col)
        self.grid[end_row][end_col] = 3
        
        # Get obstacle percentage based on difficulty
        min_pct, max_pct = getattr(self, 'obstacle_range', (0.25, 0.3))  # Default to Medium
        
        # Generate random obstacles based on difficulty
        obstacles_count = int(random.uniform(min_pct, max_pct) * self.grid_size * self.grid_size)
        cells = [(r, c) for r in range(self.grid_size) for c in range(self.grid_size) 
                if (r, c) != self.start_pos and (r, c) != self.end_pos]
        obstacle_cells = random.sample(cells, obstacles_count)
        
        for r, c in obstacle_cells:
            self.grid[r][c] = 1
        
        # Draw the maze
        self.draw_maze()
        self.path_info_label.config(text="Paths Found: 0")
        
        # Update status with difficulty information
        difficulty = getattr(self, 'difficulty_var', tk.StringVar(value="Medium")).get()
        self.status_label.config(text=f"New {difficulty} maze generated with {obstacles_count} obstacles. Ready to solve!")


if __name__ == "__main__":
    root = tk.Tk()
    app = EnhancedMazeGame(root)  # Use the enhanced version
    root.mainloop()