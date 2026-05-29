# --- CodeAlpha Internship: Task 1 (Hangman Game) ---
# Muzamil Hussain - Student ID: CA/DF1/65534

import random

def play_hangman():
    # 5 asan aur alag alag words ki list (jaise PDF mein manga gaya tha)
    words_pool = ["python", "coding", "laptop", "program", "mobile"]
    
    # Randomly ek lafz chunna
    secret_word = random.choice(words_pool)
    
    # Jo lafz guess karna hai, uski jagah shuruat mein underscores (_) dikhana
    guessed_letters = []
    attempts_left = 6  # Total 6 chances hain galat guess ke liye
    
    print("=== WELCOME TO HANGMAN GAME ===")
    print("Main ne ek lafz socha hai, guess karne ki koshish karen!")
    
    # Game tab tak chalegi jab tak chances khatam na hon ya lafz guess na ho jaye
    while attempts_left > 0:
        # Screen par dikhane ke liye lafz banana (e.g., p _ t h _ n)
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
                
        print("\nWord status: " + display_word)
        print(f"Baqi bachi hui chances: {attempts_left}")
        
        # User se ek letter input lena
        guess = input("Ek letter enter karen: ").lower().strip()
        
        # Check karna ke input sahi hai ya nahi
        if len(guess) != 1 or not guess.isalpha():
            print("Galti! Sirf ek single letter enter karen.")
            continue
            
        # Agar user pehle hi wo letter guess kar chuka ho
        if guess in guessed_letters:
            print("Aap yeh letter pehle hi guess kar chuke hain! Kuch aur try karen.")
            continue
            
        # Letter ko guessed list mein add karna
        guessed_letters.append(guess)
        
        # Check karna ke letter sahi lafz mein hai ya nahi
        if guess in secret_word:
            print(f"Wah! '{guess}' bilkul sahi letter hai.")
        else:
            print(f"Afsos! '{guess}' is lafz mein nahi hai.")
            attempts_left -= 1  # Ek chance kam ho jayegi
            
        # Jeet ka check: Agar saare underscores khatam ho gaye hon
        won = True
        for letter in secret_word:
            if letter not in guessed_letters:
                won = False
                break
                
        if won:
            print(f"\n🎉 Mubarak ho! Aap jeet gaye! Sahi lafz tha: '{secret_word}'")
            return

    # Agar saari chances khatam ho jayen
    print(f"\n❌ Game Over! Aap ki saari chances khatam ho gayin. Sahi lafz tha: '{secret_word}'")

# Game ko shuru karne ke liye function call
play_hangman()