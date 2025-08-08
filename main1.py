import tkinter as tk
import random
import time
import threading
import winsound  # Built-in on Windows

# Function to play chicken cluck
def play_cluck():
    try:
        winsound.PlaySound("cluck.wav", winsound.SND_FILENAME)  # Custom sound
    except:
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)  # Fallback beep

# Function to pop up chicken
def distract():
    threading.Thread(target=play_cluck, daemon=True).start()

    # Create popup window
    window = tk.Tk()
    window.title("🐔 Distracting Chicken")
    window.geometry("400x400+{}+{}".format(random.randint(100, 800), random.randint(100, 500)))
    window.attributes("-topmost", True)

    # Show chicken image if available
    try:
        img = tk.PhotoImage(file="chicken.png")
        label_img = tk.Label(window, image=img)
        label_img.image = img  # Prevent garbage collection
        label_img.pack()
    except:
        label_img = tk.Label(window, text="🐔", font=("Arial", 80))
        label_img.pack()

    # Random funny message
    messages = [
        "LOOK AT ME! 🐔",
        "BAWK BAWK!",
        "STOP WORKING!",
        "I DEMAND ATTENTION!",
        "FEED ME COOKIES!"
    ]
    label_text = tk.Label(window, text=random.choice(messages), font=("Comic Sans MS", 18))
    label_text.pack()

    # Close after 5 seconds
    window.after(5000, window.destroy)
    window.mainloop()

# Main loop
def distraction_loop():
    while True:
        delay = random.randint(15, 16)  # Every 30 sec to 2.5 min
        time.sleep(delay)
        threading.Thread(target=distract).start()

if __name__ == "__main__":
    print("🐔 Distracting Chicken is running...")
    distraction_loop()