# CSI-2120FinalProject
1. Header:
- Group 6 Section 5 Timing Side Channel 
- by Kyle Sierota and Luca Cottone

** This demonstrates why a timing leak drops password cracking from O(nᵏ) to O(n·k) **

2. Requirements:
- Python 3.11 with IDE like VS Code 

3. Installation:
- Open terminal
- unzip Group6_FinalProject.zip
- cd Group6_FinalProject
- pip install python

4. Running:
- Type: 'python brute_force.py' in VS Code's terminal to run the brute force. Enter a pin and click enter, it will show the time to crack. It will prompt for another pin, this time 6 digits. Enter a pin and watch it run through all of the guesses until it finds the pin. 
- The setup for the side channel timing attack is quite similar, type in: 'side_channel_timing.py' and type in a 4 digit pin to be cracked, then type a 6 digit after that is finished.

5. Testing:
- to test, fill this table in while you are running the program to see the results. the brute force tells you how long it took, but the side channel timing attack will require manual counting after running to track the time.

| type of attack | n | k | pin | observed pin | correct? | observed time |
|----------------|---|---|-----|--------------|----------|---------------|
| side channel timing | 10 | 4 | xxxx | xxxx | x | x seconds |
| side channel timing | 10 | 6 | xxxxxx | xxxxxx | x | x seconds |
| brute force | 10 | 4 | xxxx | xxxx | x | x seconds |
| brute force | 10 | 6 | xxxxxx | xxxxxx | x | x seconds |

6. File structure:
- test/      # test cases
- brute_force.py      #shows the brute force attack for pin length 4 and 6
- side_channel_attack.py      # shows the side channel attack for pin length 4 and 6
- main.py       # calls both files functions with 4 and 6 pin length 

7. Notes and limitations:
- Limiting the number of password attempts in a password completely stops both the brute force attack and the side channel timing attack.

8. AI transparency statement:
What we used Claude Opus 4.8/5.5 for:
- Claude helped with the brainstorming, debugging, and explaining of any complicated bits of code when we got stuck
- We also used Claude to review our report and ensure we covered everything the directions asked for
- Finally, Claude helped us with our grammar
