import customtkinter as ctk # Make GUI better
import tkinter as tk         # Tkinter needs to be imported for some constants
import collections
import re
import sys
import pickle # For saving/loading model 
import os     # To check if file exists

# --- GLOBAL CONFIGURATION ---
MODEL_FILE = 'sinhala_model.pkl'
CORPUS_FILE = 'sinhala_corpus.txt'


# --- 1. MODEL LOAD or TRAIN FUNCTION ---
def load_or_train_model():
    """
    Load the saved model if it exists; otherwise, train a new model from the corpus.
    """
    # 1. Healper function to load saved model
    if os.path.exists(MODEL_FILE):
        print("Loading saved model (Instant Load)...")
        try:
            with open(MODEL_FILE, 'rb') as f:
                data = pickle.load(f)
                return data['trigram_map'], data['bigram_map']
        except Exception as e:
            print(f"Error loading model: {e}. Retraining process initiated.")

    # 2. If model file not found or loading failed, train the model
    print("Model file not found. Starting full training (This may take a moment)...")

    # Load corpus
    try:
        with open(CORPUS_FILE, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: '{CORPUS_FILE}' file not found. Please create it.")
        sys.exit()

    # Clean and preprocess text
    text = text.replace("\n", " ")
    text = re.sub(r'[a-zA-Z0-9]', ' ', text)
    text = re.sub(r'[.,!?;:\"\'\-\(\)\[\]]', ' ', text)
    raw_words = text.split()
    words = [w for w in raw_words if w.strip()]

    # Build trigram and bigram maps
    trigram_map = collections.defaultdict(list)
    bigram_map = collections.defaultdict(list)

    for i in range(len(words) - 2):
        trigram_map[(words[i], words[i+1])].append(words[i+2])

    for i in range(len(words) - 1):
        bigram_map[words[i]].append(words[i+1])

    # 3. Save the model
    data_to_save = {'trigram_map': trigram_map, 'bigram_map': bigram_map}
    with open(MODEL_FILE, 'wb') as f:
        pickle.dump(data_to_save, f)
    print(f"Training complete. Model saved to {MODEL_FILE}")

    return trigram_map, bigram_map

# Load or train the model at startup
trigram_map, bigram_map = load_or_train_model()


# 2. PREDICTION FUNCTIONS 
def get_top_suggestions(word_list, n=3):
    """ Return the top n most common words from the given word list."""
    word_counts = collections.Counter(word_list)
    return word_counts.most_common(n)

def predict_next_word(input_sentence):
    input_words = input_sentence.strip().split()
    
    if len(input_words) >= 2:
        last_two = tuple(input_words[-2:]) 
        if last_two in trigram_map:
            return get_top_suggestions(trigram_map[last_two])

    if len(input_words) >= 1:
        last_word = input_words[-1] 
        if last_word in bigram_map:
            return get_top_suggestions(bigram_map[last_word])

    return None


# 3. GUI FUNCTIONS 
def update_suggestions(event=None):
    current_text = input_box.get() 
    
    if not current_text.strip():
        suggestion_var.set("Type to see suggestions...")
        return

    suggestions = predict_next_word(current_text)
    
    if suggestions:
        # Suggestions Text එක ලස්සනට පෙන්වීමට
        suggestions_text = " | ".join([word for word, count in suggestions])
        suggestion_var.set(suggestions_text)
    else:
        suggestion_var.set("... No Suggestions Found ...")


# 4. GUI SETUP (CUSTOMTKINTER) 

ctk.set_appearance_mode("System")  # Set according to system light/dark mode
ctk.set_default_color_theme("blue") # Set theme color to blue

root = ctk.CTk()
root.title("සිංහල වචන පුරෝකථනය (Sinhala Next-Word Predictor)")
root.geometry("600x250") 

# Window title
ctk.CTkLabel(root, text="Sinhala Predictor (Optimized Trigram)", 
             font=ctk.CTkFont(family="Nirmala UI", size=18, weight="bold")).pack(pady=(20, 10))

# Input Box
input_box = ctk.CTkEntry(root, width=500, font=("Nirmala UI", 16), 
                         placeholder_text=" Type your sentence here...", height=40)
input_box.pack(pady=10, padx=20)
input_box.bind("<KeyRelease>", update_suggestions) 

# Suggestions Label
suggestion_var = tk.StringVar(root, value="Type to see suggestions...")
suggestions_label = ctk.CTkLabel(root, textvariable=suggestion_var, 
                                 text_color="#1F90F2", # Suggested text color
                                 font=ctk.CTkFont(family="Nirmala UI", size=20, weight="bold"), 
                                 wraplength=550)
suggestions_label.pack(pady=(10, 30), padx=10)

# Start the application
root.mainloop()