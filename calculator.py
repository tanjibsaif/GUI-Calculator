from tkinter import*
import math
expression=""
def press(number):
    global expression
    expression+=str(number)
    equation.set(expression)
def equal_press():
    global expression
    try:
        expression=str(eval(expression))
    except:
        expression="Only number permmit"
    equation.set(expression)
def clear():
    global expression
    expression=""
    equation.set("")
def backspace():
    global expression
    if expression:
        expression=expression[:-1]
    equation.set(expression)
def root_press():
    global expression
    try:
        expression=str(math.sqrt(eval(expression)))
    except:
        expression="number input then root_sym"
    equation.set(expression)
def sin_press():
    global expression
    try:
        expression=str(math.sin(math.radians(eval(expression))))
    except:
        expression="number input then sin_sym"
    equation.set(expression)
def cos_press():
    global expression
    try:
        expression=str(math.cos(math.radians(eval(expression))))
    except:
        expression="number input then cos_sym"
    equation.set(expression)
def tan_press():
    global expression
    try:
        expression=str(math.tan(math.radians(eval(expression))))
    except:
        expression="number input then tan_sym"
    equation.set(expression)
def log_press():
    global expression
    try:
        expression=str(math.log10(eval(expression)))
    except:
        expression="number input then log_sym"
    equation.set(expression)
def ln_press():
    global expression
    try:
        expression=str(math.log(eval(expression)))
    except:
        expression="number input then ln_sym"
    equation.set(expression)
def pi_press():
    global expression
    expression+=str(math.pi)
    equation.set(expression)
def squear_press():
    global expression
    try:
        expression=str(eval(expression)**2)
    except:
        expression="Error.."
    equation.set(expression)
def inverse_press():
    global expression
    try:
        expression=str(1/eval(expression))
    except:
        expression="Error.."
    equation.set(expression)
def light_buttons(btn,color,persist=False):
    original_color=btn["bg"]
    btn.config(bg=color)
    if not persist:
        gui.after(80,lambda:btn.config(bg=original_color))

def key_press(event):
    keys={"Return":equal_press,"R":clear,"Escape":backspace,"S":sin_press,"C":cos_press,"T":tan_press,"L":log_press,"K":ln_press,"Q":squear_press,"I":inverse_press}
    if event.keysym in keys:
        keys[event.keysym]()
    elif event.char in "0123456789+-*/().%":
        press(event.char)
gui=Tk()
gui.configure(bg="white")
gui.title("A36 2K24B")
gui.geometry("300x450")
equation=StringVar()
text_expression=Entry(gui,textvariable=equation,font=("Arial",14),justify="right",border=5)
text_expression.grid(row=0,column=0,columnspan=4,ipadx=15,ipady=15,sticky="ew")
buttons_object={}
gui.bind("<Key>",key_press)
buttons=[
    ("sin",sin_press),("cos",cos_press),("tan",tan_press),("log",log_press),
    ("(-)",lambda:press("(")),(".,,,",lambda:press(".,,,")),("ln",ln_press),("hyp",lambda:press("hyp")),
    ("\u03C0",pi_press),("^",lambda:press("**")),("(",lambda:press("(")),(")",lambda:press(")")),
    ("x\u00B2",squear_press),("\u00B9/x",inverse_press),(",",lambda:press(",")),("M+",lambda:press("M+")),
    ("AC",clear),("\u232B",backspace),("\u221A",root_press),("%",lambda:press("%")),
    ("7",lambda:press("7")),("8",lambda:press("8")),("9",lambda:press("9")),("/",lambda:press("/")),
    ("4",lambda:press("4")),("5",lambda:press("5")),("6",lambda:press("6")),("*",lambda:press("*")),
    ("1",lambda:press("1")),("2",lambda:press("2")),("3",lambda:press("3")),("-",lambda:press("-")),
    ("0",lambda:press("0")),(".",lambda:press(".")),("=",equal_press),("+",lambda:press("+")),   
]
# for  i,(text,cmd) in enumerate(buttons):
#     btn=Button(gui,text=text,command=lambda  text=text,command=cmd:[
#         command(),light_buttons(buttons_object[text],"blue" if text!="=" else "pink",persist=(text=="="))
#     ],width=6,height=2,font=("Arial",14),fg="white",bg="red")
#     btn.grid(row=1+i//4,column=i%4)
#     buttons_object[text]=btn
# gui.mainloop()
for i,(text,cmd) in enumerate(buttons):
    btn=Button(gui,text=text, command=lambda text=text,command=cmd:[
        command(),light_buttons(buttons_object[text],"green" if text!="=" else "pink",persist=(text=="="))
    ],width=6,height=2,font=("Arial",14),fg="white",bg="red" )
    btn.grid(row=1+i//4,column=i%4)
    buttons_object[text]=btn

gui.mainloop()