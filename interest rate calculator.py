from tkinter import *
w = Tk()
w.title("Interest rate calculator")
w.geometry("400x400")
def handle_keypress(event):
    print(event.char)
w.bind("<Key>",handle_keypress)
def handle_click(event):
    p = int(input("What is your principle?"))
    r = int(input("What is your annual interest rate?"))
    t = int(input("How long have you invested this money?"))
    answer = p*t*r
    print(answer,"is your interest rate")    
b = Button(text = "To caluclate press here")
b.pack()
b.bind("<Button-1>",handle_click)
w.mainloop()