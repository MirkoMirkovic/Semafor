import tkinter as tk

prozor = tk.Tk()
prozor.title("Semafor2")
prozor.geometry("500x300")
prozor.config(bg="#1a1a2e")

#Kos tim 1
tim1_kos1 = 0

#labela za rezultat
rezultat_label = tk.Label(prozor,text="0",font=("Arial",40,"bold"),bg="#1a1a2e",fg="#00ff88")
rezultat_label.pack()

#dodavanje poena
def dodaj_kos1():
    global tim1_kos1
    tim1_kos1 = tim1_kos1 + 1
    rezultat_label.config(text=str(tim1_kos1))

dugme1 = tk.Button(prozor,text="+1",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos1)    
dugme1.pack()

#Oduzimanje poena
def oduzmi_poen():
    global tim1_kos1
    if tim1_kos1 > 0:
        tim1_kos1 = tim1_kos1 - 1
        rezultat_label.config(text=str(tim1_kos1))

dugme2 = tk.Button(prozor,text="-1",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=oduzmi_poen)    
dugme2.pack()      


prozor.mainloop()