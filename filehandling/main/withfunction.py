import os

with open(os.path.join(os.path.dirname(__file__),"newtext.txt"),"a") as f:
    f.write("Hello World!")
    f.read()