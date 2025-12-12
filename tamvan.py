import time
import sys

RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"

lyrics = [
    (f"\n{CYAN}Emang lagi tamvan{RESET}", 0.09),
    (f"{GREEN}Ku memang lagi tamvan 😎{RESET}", 0.10),
    (f"{CYAN}Tamvan tamvan gini{RESET}", 0.10),
    (f"{GREEN}kamu masih tak mau 😗{RESET}", 0.11),
    (f"{RED}Emang kamu syantik, kau benar-benar syantik 😍{RESET}", 0.10)
]

delays = [1.5, 1.1, 1.1, 1.1, 1.1]

def animate_text(text, char_delay):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(char_delay)
    print()

for i, (text, d) in enumerate(lyrics):
    animate_text(text, d)
    time.sleep(delays[i])
