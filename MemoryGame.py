# import tkinter as tk
# from tkinter import messagebox
# from PIL import Image, ImageTk
# import random
# import os
# import json
# import time

# # --- Configuration ---
# IMAGE_FOLDER = r"D:\OneDrive\Documents\fruitimages"
# BACKGROUND_COLOR = "#f5f5f5"
# HIGH_SCORE_FILE = "memory_highscores.json"

# # --- High Score Handling ---
# def load_highscores():
#     """Loads high scores from a JSON file, or returns an empty dict if not found."""
#     if not os.path.exists(HIGH_SCORE_FILE):
#         return {}
#     try:
#         with open(HIGH_SCORE_FILE, 'r') as f:
#             return json.load(f)
#     except (IOError, json.JSONDecodeError):
#         return {}

# def save_highscores(scores):
#     """Saves high scores to a JSON file."""
#     try:
#         with open(HIGH_SCORE_FILE, 'w') as f:
#             json.dump(scores, f, indent=4)
#     except IOError:
#         print("Warning: Could not save high scores.")

# class MemoryGame:
#     def __init__(self, master):
#         self.master = master
#         master.title("🍎 Memory Puzzle Game")
#         master.config(bg=BACKGROUND_COLOR)
        
#         # --- Game Data ---
#         self.image_files = [
#             "apple.png", "bananas.png", "grape.png", "lemon.png",
#             "orange.png", "pear.png", "strawberry.png", "watermelon.png",
#             "cherry.png", "kiwi.png", "pomegranate.png", "raspberry.png" # Added 4 more for larger grids
#         ]
#         self.loaded_images = {} # Stores all loaded ImageTk.PhotoImage objects
#         self.back_img = None     # Stores the card back image
#         self.current_images = [] # Images currently used in the grid
#         self.highscores = load_highscores()
        
#         # --- Game State Variables ---
#         self.rows = 4
#         self.cols = 4
#         self.buttons = []
#         self.first_button = None
#         self.first_card_index = None
#         self.lock = False
#         self.matches_found = 0
#         self.total_attempts = 0
#         self.game_start_time = 0
#         self.time_elapsed = 0
#         self.timer_id = None

#         # Load all images required by the game
#         self._load_all_images()

#         # --- Setup UI Components ---
#         self._setup_menu()
#         self._setup_stats_frame()
        
#         # Frame for the cards
#         self.card_frame = tk.Frame(master, bg=BACKGROUND_COLOR)
#         self.card_frame.pack(padx=20, pady=10)
        
#         # Start the game
#         self.reset_game(self.rows, self.cols)

#     # --- Image Loading Methods ---
#     def _load_all_images(self):
#         """Loads all fruit images and the card back image."""
        
#         # Load fruit images
#         for img_file in self.image_files:
#             img_path = os.path.join(IMAGE_FOLDER, img_file)
#             if os.path.exists(img_path):
#                 img = Image.open(img_path).resize((90, 90))
#                 self.loaded_images[img_file] = ImageTk.PhotoImage(img)
#             else:
#                 print(f"Missing fruit image: {img_path}")
        
#         # Load back image
#         back_img_path = os.path.join(IMAGE_FOLDER, "back.jpg")
#         try:
#             self.back_img = ImageTk.PhotoImage(Image.open(back_img_path).resize((90, 90)))
#         except Exception as e:
#             print(f"Error loading back.jpg: {e}. Using default button.")
#             self.back_img = None
    
#     # --- UI Setup Methods ---
#     def _setup_menu(self):
#         """Creates the main menu bar with game options."""
#         menubar = tk.Menu(self.master)
#         self.master.config(menu=menubar)

#         # Game Menu
#         game_menu = tk.Menu(menubar, tearoff=0)
#         menubar.add_cascade(label="Game", menu=game_menu)
#         game_menu.add_command(label="New Game", command=lambda: self.reset_game(self.rows, self.cols))
#         game_menu.add_command(label="High Scores", command=self.show_highscores)
#         game_menu.add_command(label="Exit", command=self.master.quit)

#         # Difficulty Menu
#         difficulty_menu = tk.Menu(menubar, tearoff=0)
#         menubar.add_cascade(label="Difficulty", menu=difficulty_menu)
#         difficulty_menu.add_command(label="Easy (3x4)", command=lambda: self.reset_game(3, 4)) # 6 Pairs
#         difficulty_menu.add_command(label="Medium (4x4)", command=lambda: self.reset_game(4, 4)) # 8 Pairs
#         difficulty_menu.add_command(label="Hard (4x6)", command=lambda: self.reset_game(4, 6)) # 12 Pairs

#     def _setup_stats_frame(self):
#         """Creates and packs the frame for stats labels (Timer and Attempts)."""
#         stats_frame = tk.Frame(self.master, bg=BACKGROUND_COLOR)
#         stats_frame.pack(pady=(0, 10))

#         # Timer Label
#         self.timer_label = tk.Label(stats_frame, text="Time: 0:00", bg=BACKGROUND_COLOR, font=("Arial", 14, "bold"), fg="#333333")
#         self.timer_label.pack(side=tk.LEFT, padx=15)
        
#         # Attempts/Accuracy Label
#         self.stats_label = tk.Label(stats_frame, text="Attempts: 0 | Matches: 0", bg=BACKGROUND_COLOR, font=("Arial", 12))
#         self.stats_label.pack(side=tk.LEFT, padx=15)

#     # --- Game Logic Methods ---
#     def _stop_timer(self):
#         """Stops the game timer."""
#         if self.timer_id:
#             self.master.after_cancel(self.timer_id)
#             self.timer_id = None
            
#     def _update_timer(self):
#         """Updates the timer label every second."""
#         if self.game_start_time > 0:
#             self.time_elapsed = int(time.time() - self.game_start_time)
#             minutes = self.time_elapsed // 60
#             seconds = self.time_elapsed % 60
#             self.timer_label.config(text=f"Time: {minutes}:{seconds:02d}")
#             self.timer_id = self.master.after(1000, self._update_timer)

#     def update_stats_display(self):
#         """Updates the stats label."""
#         if self.total_attempts > 0:
#             accuracy = (self.matches_found / self.total_attempts) * 100
#         else:
#             accuracy = 0
            
#         stats_text = f"Attempts: {self.total_attempts} | Matches: {self.matches_found} | Acc: {accuracy:.0f}%"
#         self.stats_label.config(text=stats_text)

#     def reset_game(self, rows, cols):
#         """Initializes or resets the game board based on rows and columns."""
        
#         self._stop_timer()

#         # Update grid size
#         self.rows = rows
#         self.cols = cols
#         num_pairs = (rows * cols) // 2
        
#         if num_pairs > len(self.loaded_images):
#              messagebox.showerror("Error", f"Cannot create a {rows}x{cols} grid. Only {len(self.loaded_images)} unique images available.")
#              return
             
#         # Clear existing buttons from the frame
#         for widget in self.card_frame.winfo_children():
#             widget.destroy()
#         self.buttons.clear()

#         # Reset state
#         self.matches_found = 0
#         self.total_attempts = 0
#         self.first_button = None
#         self.first_card_index = None
#         self.lock = False
#         self.game_start_time = time.time()
#         self.time_elapsed = 0

#         # Create card list
#         available_images = list(self.loaded_images.values())
#         selected_images = available_images[:num_pairs]
#         self.current_images = selected_images * 2
#         random.shuffle(self.current_images)

#         # Recreate grid of buttons
#         for r in range(rows):
#             row = []
#             for c in range(cols):
#                 index = r * cols + c
#                 btn = tk.Button(
#                     self.card_frame, 
#                     image=self.back_img,
#                     command=lambda i=index, r=r, c=c: self.flip_card(i, r, c),
#                     bd=0,
#                     relief=tk.FLAT, 
#                     bg="#ffffff",
#                     activebackground="#e0e0e0",
#                     width=90, height=90 # Fix button size
#                 )
#                 row.append(btn)
#                 btn.grid(row=r, column=c, padx=5, pady=5)
#             self.buttons.append(row)
        
#         self.update_stats_display()
#         self._update_timer() # Start the timer

#     def flip_card(self, index, row, col):
#         """Handles the logic when a card is clicked."""
#         button = self.buttons[row][col]

#         # Ignore if locked, already matched (DISABLED), or already face-up
#         if self.lock or button["state"] == tk.DISABLED or button["image"] == str(self.current_images[index]):
#             return

#         # Show the front image
#         button.config(image=self.current_images[index])
#         self.master.update()

#         if self.first_button is None:
#             # First card flipped
#             self.first_card_index = index
#             self.first_button = button
#         else:
#             # Second card flipped
#             self.total_attempts += 1 

#             if self.current_images[index] == self.current_images[self.first_card_index]:
#                 # Match found: Disable and highlight
#                 self.matches_found += 1
#                 self.first_button.config(state=tk.DISABLED, relief=tk.RAISED, bg="#ccffcc", highlightbackground="green")
#                 button.config(state=tk.DISABLED, relief=tk.RAISED, bg="#ccffcc", highlightbackground="green")
                
#                 self.first_button = None
#                 self.first_card_index = None
                
#                 # Check for win condition
#                 if self.matches_found == (self.rows * self.cols) // 2:
#                     self.update_stats_display()
#                     self.master.after(500, self.game_over)
#             else:
#                 # No match: Temporarily lock and flip back
#                 self.lock = True
                
#                 def hide_cards(b1=self.first_button, b2=button):
#                     b1.config(image=self.back_img)
#                     b2.config(image=self.back_img)
#                     self.lock = False

#                 self.master.after(800, hide_cards)
#                 self.first_button = None
#                 self.first_card_index = None
                
#             self.update_stats_display()

#     def game_over(self):
#         """Handles end-of-game logic, score checking, and reset prompt."""
#         self._stop_timer()

#         # Calculate Accuracy
#         accuracy = (self.matches_found / self.total_attempts) * 100 if self.total_attempts > 0 else 0
#         grid_size_str = f"{self.rows}x{self.cols}"
        
#         # Check High Score
#         is_new_record = self.check_highscores(grid_size_str, self.time_elapsed)
#         record_message = "\n\n🌟 NEW RECORD! 🌟" if is_new_record else ""

#         final_message = (
#             f"You Win! 🎉 (Difficulty: {grid_size_str})\n\n"
#             f"Time: {self.time_elapsed // 60}:{self.time_elapsed % 60:02d}\n"
#             f"Total Attempts: {self.total_attempts}\n"
#             f"Accuracy: {accuracy:.2f}%"
#             f"{record_message}\n\n"
#             f"Would you like to play again?"
#         )
        
#         response = messagebox.askyesno("🎉 Congratulations!", final_message)
        
#         if response:
#             self.reset_game(self.rows, self.cols)
#         else:
#             self.master.quit()
    
#     # --- High Score Methods ---
#     def check_highscores(self, difficulty, time_taken):
#         """Checks, updates, and saves high scores for the current difficulty."""
#         if difficulty not in self.highscores:
#             self.highscores[difficulty] = []

#         # High score list stores (time, attempts, accuracy)
#         new_score = (time_taken, self.total_attempts, self.matches_found / self.total_attempts if self.total_attempts > 0 else 0)
        
#         # Check if it's better than existing scores (lower time is better)
#         is_new_record = False
#         if not self.highscores[difficulty] or time_taken < min(s[0] for s in self.highscores[difficulty]):
#             is_new_record = True

#         self.highscores[difficulty].append(new_score)
        
#         # Sort by time and keep only the top 10
#         self.highscores[difficulty].sort(key=lambda x: x[0])
#         self.highscores[difficulty] = self.highscores[difficulty][:10]

#         save_highscores(self.highscores)
#         return is_new_record

#     def show_highscores(self):
#         """Displays the high scores in a new Toplevel window."""
#         score_window = tk.Toplevel(self.master)
#         score_window.title("Top Scores")
#         score_window.config(bg=BACKGROUND_COLOR)

#         for i, (difficulty, scores) in enumerate(self.highscores.items()):
#             # Difficulty Header
#             header = tk.Label(score_window, text=f"--- {difficulty} ---", font=("Arial", 14, "bold"), bg=BACKGROUND_COLOR)
#             header.pack(pady=(10, 5), padx=20)
            
#             # Score List
#             if not scores:
#                 tk.Label(score_window, text="No scores yet.", bg=BACKGROUND_COLOR).pack()
#             else:
#                 score_text = ""
#                 for rank, score in enumerate(scores):
#                     minutes = score[0] // 60
#                     seconds = score[0] % 60
#                     accuracy = score[2] * 100
#                     score_text += f"#{rank+1}: Time: {minutes}:{seconds:02d} | Attempts: {score[1]} | Acc: {accuracy:.0f}%\n"
                
#                 tk.Label(score_window, text=score_text, justify=tk.LEFT, bg=BACKGROUND_COLOR, font=("Courier", 11)).pack(padx=20)

# # --- Main Application Loop ---
# if __name__ == "__main__":
#     root = tk.Tk()
#     # Check if the required folder exists before initializing
#     if not os.path.isdir(IMAGE_FOLDER):
#         messagebox.showerror("Setup Error", f"Image folder not found: {IMAGE_FOLDER}\nPlease check the path and ensure images are present.")
#     else:
#         game = MemoryGame(root)
#     root.mainloop()

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import os

# --- Configuration ---
IMAGE_FOLDER = r"D:\OneDrive\Documents\fruitimages"
BACKGROUND_COLOR = "#f5f5f5"

# --- Create Main Window ---
root = tk.Tk()
root.title("🍎 Memory Puzzle Game")
root.config(bg=BACKGROUND_COLOR)

# --- Image Files ---
image_files = [
    "apple.png", "bananas.png", "grape.png", "lemon.png",
    "orange.png", "pear.png", "strawberry.png", "watermelon.png"
]

# --- Load Images (after root creation) ---
images = []
for img_file in image_files:
    img_path = os.path.join(IMAGE_FOLDER, img_file)
    if os.path.exists(img_path):
        # Increased size slightly for better card look
        img = Image.open(img_path).resize((90, 90)) 
        images.append(ImageTk.PhotoImage(img))
    else:
        print("Missing:", img_path)

# --- Load back.jpg ---
back_img_path = os.path.join(IMAGE_FOLDER, "back.jpg")
try:
    back_img = ImageTk.PhotoImage(Image.open(back_img_path).resize((90, 90)))
except Exception as e:
    print(f"Error loading back.jpg: {e}")
    back_img = None

# --- Game State Variables ---
card_images = []
buttons = []
first_card = None
first_button = None
lock = False
matches_found = 0
total_attempts = 0
stats_label = None
feedback_label_ref = None # Global reference for the dynamic feedback label
player_turn = 1
player_scores = [0, 0]
multiplayer = False


# --- Feedback System (Visual) ---
def show_feedback_message(msg, color):
    """Shows a temporary feedback message centrally located above the cards."""
    global feedback_label_ref
    
    # 1. Clear any existing message immediately
    if feedback_label_ref and feedback_label_ref.winfo_exists():
        feedback_label_ref.destroy()
        
    # 2. Create the new label and pack it into the dedicated frame
    feedback_label_ref = tk.Label(
        feedback_frame, 
        text=msg, 
        fg=color, 
        font=("Arial", 16, "bold"), 
        bg=BACKGROUND_COLOR
    )
    # Use pack for clean centering within the frame
    feedback_label_ref.pack(side=tk.TOP) 
    
    # 3. Schedule destruction after 800ms
    root.after(800, lambda: feedback_label_ref.destroy() if feedback_label_ref and feedback_label_ref.winfo_exists() else None)


def flash_button(btn, flash_color):
    """Briefly flashes a button to provide visual feedback for match/mismatch."""
    original_color = btn.cget("bg")
    btn.config(bg=flash_color)
    root.after(300, lambda: btn.config(bg=original_color))


# --- Stats Display ---
def update_stats_display():
    """Updates the stats label based on game mode."""
    global stats_label, total_attempts, matches_found, player_turn
    
    if total_attempts > 0:
        accuracy = (matches_found / total_attempts) * 100
    else:
        accuracy = 0

    if multiplayer:
        stats_text = (
            f"P1 Score: {player_scores[0]} | P2 Score: {player_scores[1]} | "
            f"Turn: Player {player_turn}"
        )
    else:
        stats_text = f"Attempts: {total_attempts} | Matches: {matches_found} | Accuracy: {accuracy:.2f}%"

    stats_label.config(text=stats_text)


# --- Flip Logic ---
def flip_card(row, col, button):
    """Handles card flipping, matching, and scoring logic."""
    global first_card, first_button, lock, matches_found, total_attempts, player_turn

    if lock or button["state"] == tk.DISABLED:
        return

    # If already flipped, ignore
    if back_img and button["image"] != str(back_img):
        return

    # Show the front image
    button.config(image=card_images[row * 4 + col])
    root.update()

    if first_card is None:
        # First card flipped
        first_card = card_images[row * 4 + col]
        first_button = button
    else:
        # Second card flipped
        total_attempts += 1
        second_card = card_images[row * 4 + col]

        if second_card == first_card:
            # --- MATCH FOUND ---
            matches_found += 1
            
            # Visual feedback
            flash_button(first_button, "#90EE90") # Light Green
            flash_button(button, "#90EE90")
            show_feedback_message("Matched! ✅", "green")

            # Disable buttons
            first_button.config(state=tk.DISABLED, relief=tk.SUNKEN)
            button.config(state=tk.DISABLED, relief=tk.SUNKEN)

            # Update scores in multiplayer
            if multiplayer:
                player_scores[player_turn - 1] += 1

            # Win check
            if matches_found == len(card_images) // 2:
                root.after(600, game_over)
        else:
            # --- MISMATCH ---
            lock = True
            
            # Visual feedback
            flash_button(first_button, "#FFB6C1") # Light Red/Pink
            flash_button(button, "#FFB6C1")
            show_feedback_message("Try Again ❌", "red")

            def hide_cards(b1=first_button, b2=button):
                global lock, player_turn
                # Flip back
                if back_img:
                    b1.config(image=back_img)
                    b2.config(image=back_img)
                lock = False
                
                # Change turn in multiplayer (only on mismatch)
                if multiplayer:
                    player_turn = 2 if player_turn == 1 else 1
                update_stats_display()

            root.after(800, hide_cards)

        first_card = None
        first_button = None
        update_stats_display()


# --- Game Over Logic ---
def game_over():
    """Displays the final score and prompts to play again."""
    if multiplayer:
        if player_scores[0] > player_scores[1]:
            winner = "Player 1 🏆"
        elif player_scores[1] > player_scores[0]:
            winner = "Player 2 🏆"
        else:
            winner = "It's a Tie!"
        message = f"Game Over!\n\n{winner}\nP1: {player_scores[0]} | P2: {player_scores[1]}"
    else:
        accuracy = (matches_found / total_attempts) * 100 if total_attempts > 0 else 0
        message = f"You Win! 🎉\n\nTotal Attempts: {total_attempts}\nAccuracy: {accuracy:.2f}%"

    if messagebox.askyesno("🎮 Game Over", f"{message}\n\nPlay again?"):
        reset_game()
    else:
        root.quit()


# --- Game Reset ---
def reset_game():
    """Sets up the board for a new game."""
    global card_images, buttons, first_card, first_button, lock, matches_found, total_attempts
    global player_scores, player_turn

    matches_found = 0
    total_attempts = 0
    first_card = None
    first_button = None
    lock = False
    player_scores = [0, 0]
    player_turn = 1

    # Clear existing buttons
    for row in buttons:
        for btn in row:
            btn.grid_forget()
    buttons.clear()

    # Shuffle cards
    card_images = images * 2
    random.shuffle(card_images)

    # Create 4x4 grid of buttons
    for i in range(4):
        row = []
        for j in range(4):
            btn = tk.Button(
                frame,
                image=back_img,
                command=lambda r=i, c=j: flip_card(r, c, buttons[r][c]),
                bd=0,
                relief=tk.FLAT,
                bg="#ffffff",
                activebackground="#e0e0e0",
                width=90, height=90 # Fixed size for consistent layout
            )
            row.append(btn)
            btn.grid(row=i, column=j, padx=5, pady=5)
        buttons.append(row)

    update_stats_display()


# --- Choose Game Mode ---
def choose_game_mode():
    """Asks the user to select Single Player or Multiplayer."""
    global multiplayer
    # Use a custom dialog or messagebox to set the mode
    response = messagebox.askyesno("Game Mode", "Do you want to play Multiplayer? (No for Single Player)")
    multiplayer = response


# --- GUI Setup ---

choose_game_mode()

# 1. Stats Label (Top)
stats_label = tk.Label(root, text="", bg=BACKGROUND_COLOR, font=("Arial", 12))
stats_label.pack(pady=(10, 0))

# 2. Dedicated Feedback Frame (NEW - For temporary messages)
feedback_frame = tk.Frame(root, bg=BACKGROUND_COLOR, height=30)
feedback_frame.pack(fill='x', pady=5)

# 3. Card Frame (Bottom)
frame = tk.Frame(root, bg=BACKGROUND_COLOR)
frame.pack(padx=20, pady=10)

reset_game()
root.mainloop()