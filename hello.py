import time
#the below one is the banner

banner = r"""
╔══════════════════════════════════════════════╗
║                                              ║
║            🌟 HELLO, WORLD! 🌟              ║
║                                              ║
╚══════════════════════════════════════════════╝
"""

for line in banner.splitlines():
    print(line)
    time.sleep(0.1)

print("\n🚀 Initializing greeting sequence...")
time.sleep(1)

print("\n✨ Welcome to the magnificent realm of Python! ✨")
print("\n🎉 HELLO, WORLD! 🎉")

#this is a sample code

#the upgraded helloworld code 

from pyfiglet import figlet_format
from termcolor import colored
import time

text = figlet_format("HELLO WORLD", font="slant")

for color in ["red", "yellow", "green", "cyan", "blue", "magenta"]:
    print(colored(text, color))
    time.sleep(0.3)
#as of now the end of code may expect the add ons.