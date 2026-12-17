from tkinter import*
from tkinter import messagebox

root=Tk()
root.config(bg="#132b43")
root.resizable("False","False")
root.geometry("600x600")
root.title("Tic Tac Toe")
l=[  ["","",""] ,["","",""] ,["","",""]   ]
t=0
r=" "
def over():
    if messagebox.askyesno("Game over", "Do you want to start again?")==True:
        start()
    else:
        root.destroy()
        

def check():
    if l[0][0]=="x" and l[0][1]=="x" and l[0][2]=="x":
        messagebox.showinfo("Game Over", "X won")
        over()
    elif l[0][0]=="x" and l[1][0]=="x" and l[2][0]=="x":
        messagebox.showinfo("Game Over", "X won")
        over()
    elif l[0][0]=="x" and l[1][1]=="x" and l[2][2]=="x":
        messagebox.showinfo("Game Over", "X won")
        over()
    elif l[0][1]=="x" and l[1][1]=="x" and l[2][1]=="x":
        messagebox.showinfo("Game Over", "X won")
        over()
    elif l[1][0]=="x" and l[1][1]=="x" and l[1][2]=="x":
        messagebox.showinfo("Game Over", "X won")
        over()
    elif l[2][0]=="x" and l[2][1]=="x" and l[2][2]=="x":
        messagebox.showinfo("Game Over", "X won")  
        over()
    elif l[0][2]=="x" and l[1][2]=="x" and l[2][2]=="x":
        messagebox.showinfo("Game Over", "X won")
        over()
    elif l[0][2]=="x" and l[1][1]=="x" and l[2][0]=="x":
        messagebox.showinfo("Game Over", "X won") 
        over() 
        
        
    elif l[0][0]=="o" and l[0][1]=="o" and l[0][2]=="o":
        messagebox.showinfo("Game Over", "O won")
        over()
    elif l[0][0]=="o" and l[1][0]=="o" and l[2][0]=="o":
        messagebox.showinfo("Game Over", "O won")
        over()
    elif l[0][0]=="o" and l[1][1]=="o" and l[2][2]=="o":
        messagebox.showinfo("Game Over", "O won")
        over()
    elif l[0][1]=="o" and l[1][1]=="o" and l[2][1]=="o":
        messagebox.showinfo("Game Over", "O won")
        over()
    elif l[1][0]=="o" and l[1][1]=="o" and l[1][2]=="o":
        messagebox.showinfo("Game Over", "O won")
        over()
    elif l[2][0]=="o" and l[2][1]=="o" and l[2][2]=="o":
        messagebox.showinfo("Game Over", "O won")  
        over()
    elif l[0][2]=="o" and l[1][2]=="o" and l[2][2]=="o":
        messagebox.showinfo("Game Over", "O won")
        over()
    elif l[0][2]=="o" and l[1][1]=="o" and l[2][0]=="o":
        messagebox.showinfo("Game Over", "O won") 
        over() 
    




def click(grid):
    grid=str(grid)
    global t
    t+=1
    if t%2==0:
        p="x"
        color="black"
    else:
        p="o"
        color="green"
    row,col=int(grid[0])-1,int(grid[1])-1
    l[row][col]=p
    if grid=="11":
        g11.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="12":
        g12.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="13":
        g13.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="21":
        g21.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="22":
        g22.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="23":
        g23.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="31":
        g31.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="32":
        g32.config(text=p,state="disabled",disabledforeground=color)
    elif grid=="33":
        g33.config(text=p,state="disabled",disabledforeground=color)
    
    check()
    
    if t==9:
        over()
    
    
    
def start():
    global l
    l=[  ["","",""] ,["","",""] ,["","",""]   ]
    global t
    t=0
    global r
    r=" "
    buttons=[g11,g12,g13,g21,g22,g23,g31,g32,g33]
    for i in buttons:
        i.config(text="",state="normal")




    
g11=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(11))
g11.place(x=100,y=100)
g12=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(12))
g12.place(x=250,y=100)
g13=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(13))
g13.place(x=400,y=100)

g21=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(21))
g21.place(x=100,y=250)
g22=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(22))
g22.place(x=250,y=250)
g23=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(23))
g23.place(x=400,y=250)

g31=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(31))
g31.place(x=100,y=400)
g32=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(32))
g32.place(x=250,y=400)
g33=Button(root,font=("Impact",50),height=1,width=4,command=lambda:click(33))
g33.place(x=400,y=400)

root.mainloop()
