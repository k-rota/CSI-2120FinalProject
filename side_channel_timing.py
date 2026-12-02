from time import sleep
#from brute_force import crack_6_pin, crack_4_pin, enter_6_pin, enter_4_pin
import timeit

#import numpy as np
#from tracemalloc import start


#Measures the time of each trial
def MeasureTime4(password,i):
    #Test code for timeit 
    for m in range(4): 
        if i[m] != password[m]:
             return False
    return True

def MeasureTime6(password,i):
    #Test code for timeit 
    for m in range(6): 
        if i[m] != password[m]:
             return False
    return True

def compare(times,guess): #Compares the time taken to check each character and decides which character is the correct one
    if max(times) == times[0]:
        guess.append("0")
    elif max(times) == times[1]:
        guess.append("1")
    elif max(times) == times[2]:
        guess.append("2")
    elif max(times) == times[3]:
       guess.append("3")
    elif max(times) == times[4]:
        guess.append("4")
    elif max(times) == times[5]:
        guess.append("5")
    elif max(times) == times[6]:
        guess.append("6")
    elif max(times) == times[7]:
        guess.append("7")
    elif max(times) == times[8]:
        guess.append("8")
    elif max(times) == times[9]:
        guess.append("9")
    else:
        print("Error")
        print(max(times))
    print(guess)

def time4_attack(password):
    times = []
    guess = []
    i = "0123456789"
    n = 0
    #First Iteration
    while n <= 9:
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime4(password,i), repeat=1000, number=1000)
        #print(min(times))
        times.append(min(time))
        #print(min(time))
        #print(i)
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)

   #Second Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime4(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

    #Third Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime4(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

    #Fourth Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime4(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

def time6_attack(password):
    times = []
    guess = []
    i = "0123456789"
    n = 0
    #First Iteration
    while n <= 9:
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime6(password,i), repeat=1000, number=1000)
        #print(min(times))
        times.append(min(time))
        #print(min(time))
        #print(i)
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

    #Second Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime6(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)
    
    #Third Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime6(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)
    
    #Fourth Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime6(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

    #Fifth Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime6(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

    #Sixth Iteration
    times = [] #Reset times list for the next iteration
    i = "0123456789" #reset i
    n = 0 #reset n
    while n <= 9:
        l = "".join(guess) + i #We know the first character. Append to beginning of i to check the 2nd character
        print(l)
        #use timit to measure the time taken to check the password
        time = timeit.repeat(lambda: MeasureTime6(password,l), repeat=1000, number=1000)
        times.append(min(time))
        print(min(time))
        i = i[1:] + i[0] #move the first character to the end of the string
        n += 1
    compare(times,guess)
    print(guess)

def fourpassword():
    password = input("Please enter a 4 digit pin to be cracked: ")
    if len(password) == 4:
        time4_attack(password)
    else:
        print("Your pin must be 4 numbers long. Please try again")
        fourpassword()
def sixpassword():
    password = input("Please enter a 6 digit pin to be cracked: ")
    if len(password) == 6:
        time6_attack(password)
    else:
        print("Your pin must be 6 numbers long. Please try again")
        sixpassword()
def main():
    fourpassword()
    sixpassword()

main()
# import string

# #enter_pin()

# def measure_time(pin, guess):
#     total = 0.0 
