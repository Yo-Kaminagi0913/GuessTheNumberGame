import sys
import random

MAX_ATTEMPTS = 5

def main():
    args = sys.argv
    if len(args) < 3:
        print("Error: python3 main.py <arg1> <arg2>")
        return
    
    try:
        n = int(args[1])
        m = int(args[2])
    except ValueError:
        print("Error: arg1 and arg2 must be integer")
        return
    
    if(n > m):
        print("Error: <min_n> must be less than or equal to <max_m>")
        return
    
    randNum = random.randint(n, m)

    for attempt in range(1, MAX_ATTEMPTS + 1):
        raw = input(f"Input answer (attempt {attempt}/{MAX_ATTEMPTS}) :")
        
        try:
            answer = int(raw)
        except ValueError:
            print("Pleas input an integer.")
            continue

        if answer == randNum:
            print("Excellent!")
            return
        else:
            print("Miss...")

    print(f"Game over! The correct number was {randNum}.")

if __name__ == "__main__":
    main()