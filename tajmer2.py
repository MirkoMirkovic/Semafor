import tkinter as tk

prozor = tk.Tk()
prozor.title("Semafor2")
prozor.geometry("1000x800")
prozor.config(bg="#1a1a2e")

#vreme
sekunde = 720
tajmer_radi = False

#Labela za tajmer
tajmer_label = tk.Label(prozor,text="0",font=("Arial",40,"bold"),bg="#1a1a2e",fg="#00ff88")
tajmer_label.pack()

#Tajmer
def tajmer():
    global sekunde
    if tajmer_radi:
        sekunde = sekunde - 1
        minuti = sekunde // 60
        sek = sekunde % 60
        #Ovako vreme izgleda kao 12:00
        vreme =str(minuti) + ":" + str(sek)
        tajmer_label.config(text=vreme)
        prozor.after(1000,tajmer)

def stop_start():
    global tajmer_radi
    if tajmer_radi == True:
        tajmer_radi = False
    else:
        tajmer_radi = True
        tajmer()

    

#dugme
dugme1 = tk.Button(prozor,text="Stop/Start",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=stop_start)  
dugme1.pack()  


prozor.mainloop()