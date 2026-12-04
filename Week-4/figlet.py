import random
import sys
from pyfiglet import Figlet
figlet = Figlet()
fonts = figlet.getFonts()
if len(sys.argv) ==1:
    font = random.choice(fonts)
elif len(sys.argv) == 3 :
    if sys.argv[1] == "-f" or sys.argv[1] == "--font":
        font = sys.argv[2]
        if font not in fonts:
            print("Invalid font")
            sys.exit(1)
    else:
        print("Invalid usage")
        sys.exit(1)
    text = input("input: ")
    figlet.setFont(font=font)
    print(figlet.renderText(text))
