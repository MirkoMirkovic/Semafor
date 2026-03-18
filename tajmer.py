import tkinter as tk

prozor= tk.Tk()
prozor.title("Tajmer")
prozor.geometry("300x200")

sekunde = 0

label = tk.Label(prozor,text="0",font=("Arial",40))
label.pack(pady=10)

def tajmer():
    global sekunde
    sekunde = sekunde + 1
    label.config(text=str(sekunde))
    prozor.after(1000,tajmer)

prozor.after(1000,tajmer)
prozor.mainloop()