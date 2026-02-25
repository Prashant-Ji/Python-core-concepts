import time
import sys

def play_song():
    song = [
        "Ah! Teri friend bole tu mujhe like karti hai Bolne se darti hai Mujhpe tu marti hai",
        "Dekh darr mat bolde I’ma love you, all day Dil ki tu baatein saari khol de....",
        "Tenu kara tenu notice Jadon nikle tu baahr Sachi mainu tu lagdi kamaal I promise",
        "khadi karke main car Dil kare mera, tainu kara ikrar", 
        "I notice jado nikle tu baahar Sachi mainu tu lagdi kamaal I promise", 
        "khadi karke main car Dil kare mera, tainu kara ikraar....",
        "Akeli na nazar jaya karo nazar lag jayegi...",
        "Akeli na nazar jaya karo nazar lag jayegi..."
    ]
    
    
    delays = [0.4]
    
    print("Lyrics:\n")
    time.sleep(0.4)
    
    for i, line in enumerate(song):
        words = line.split()
        for word in words:
            print(word, end=' ')
            sys.stdout.flush()
            time.sleep(delays[i % len(delays)])
        print()  # New line after each line
        time.sleep(delays[i % len(delays)] * 3)  # Pause between lines
        
play_song()