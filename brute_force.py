import time
import string

def enter_pin() -> str:
    pin = input("enter a 4-digit pin: ")
    while not (pin.isdigit() and len(pin) == 4):
        print("error, please use 4 digits.")
        enter_pin()
    return pin


def crack_pin(target_pin):
    #tracking time
    start = time.perf_counter()
    match = False

    for a in string.digits:
        for b in string.digits:
            for c in string.digits:
                for d in string.digits:
                    guess = a + b + c + d
                    print(guess)
                    if guess == target_pin:
                        match = True
                        cracked_pin = guess
                        break
                if match:
                    break        
            if match:
                break
        if match:
            break
    end = time.perf_counter()
    if match:
        #print("the pin has been cracked: ", cracked_pin, ". time to finish takes:", end - start, "seconds")
        return cracked_pin, end-start
def main():    
    pin = enter_pin()
    crack_pin(pin)