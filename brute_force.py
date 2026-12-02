import time
import string

def enter_4_pin() -> str:
    pin = input("enter a 4-digit pin: ")
    while not (pin.isdigit() and len(pin) == 4):
        print("error, please use 4 digits.")
        enter_4_pin()

    return pin


def crack_4_pin(target_pin):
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
        print("the pin has been cracked: ", cracked_pin, ". time to finish takes:", end - start, "seconds")

# pin = enter_4_pin()
# crack_4_pin(pin)

def enter_6_pin():
    pin = input("enter a 6-digit pin: ")
    while not (pin.isdigit() and len(pin) == 6):
        print("error, please use 6 digits.")
        enter_6_pin()
    return pin

def crack_6_pin(target_pin):
    #tracking time
    start = time.perf_counter()
    match = False

    for a in string.digits:
        for b in string.digits:
            for c in string.digits:
                for d in string.digits:
                    for e in string.digits:
                        for f in string.digits:
                            guess = a + b + c + d + e + f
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
                if match:
                    break
            if match:
                break
        if match:
            break
    end = time.perf_counter()
    if match:
        print("the pin has been cracked: ", cracked_pin, ". time to finish takes:", end - start, "seconds")
        return cracked_pin, end - start

def main():
    pin4 = enter_4_pin()
    crack_4_pin(pin4)
    pin6 = enter_6_pin()
    crack_6_pin(pin6)
