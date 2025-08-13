import time
import os

# Clear screen function for better visibility (works on Windows/Linux/Mac)
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Loop to print 100 sorry messages
for i in range(1, 101):
    clear_screen()
    
    # Place "LOVE U ❤" visibly at message 50
    if i == 50:
        print(f"{i}. 💙🤍😘🫂 LOVE U 🌍🤍💙😘🫂 JK forever ♾")
        time.sleep(3)  # Pause for emphasis
    else:
        print(f"{i}. I'm really sorry...muu. 🥺")
        time.sleep(0.1)  # Small delay between messages

print("\nAll I want is our bond 💗 I hope yepovum namba happy ya erupom 🫶🏼 Naa unkudave erukanum🙇🏼‍♀ Naa unna nalla paathupan🤍💙🌍💞")
