import psutil
import colorama
from colorama import Fore

def run():
    colorama.init()
    print(Fore.GREEN + "System monitor started...")
    print(f"CPU: {psutil.cpu_percent()}%")
    print(f"RAM: {psutil.virtual_memory().percent}%")

if __name__ == "__main__":
    run()
