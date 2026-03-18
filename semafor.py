import tkinter as tk

prozor = tk.Tk()
prozor.title("Semafor")
prozor.geometry("1000x800")
prozor.config(bg="#1a1a2e")

gol1 = 0
gol2 = 0
sekunde = 0

#Tim 1
tim1_label = tk.Label(prozor,text="Partizan",font=("Arial",24,"bold"),bg="#1a1a2e",fg="white")
tim1_label.pack(pady=10)

rezultat1 = tk.Label(prozor,text="0",font=("Arial",60,"bold"),bg="#1a1a2e",fg="#00ff88")
rezultat1.pack()

def dodaj_gol1():
    global gol1
    gol1 = gol1 + 1
    rezultat1.config(text=str(gol1))

dugme1 = tk.Button(prozor,text="Gol!",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_gol1)
dugme1.pack(pady=10)


#tim 2
tim2_label = tk.Label(prozor,text="Crvena Zvezda",font=("Arial",24,"bold"),bg="#1a1a2e",fg="white")
tim2_label.pack(pady=10)

rezultat2 = tk.Label(prozor,text="0",font=("Arial",60,"bold"),bg="#1a1a2e",fg="#ff4444")
rezultat2.pack()

def dodaj_gol2():
    global gol2
    gol2 = gol2 + 1
    rezultat2.config(text=str(gol2))

dugme2 = tk.Button(prozor,text="Gol!",font=("Arial",14,"bold"),bg="#ff4444",fg="black",padx=20,pady=10,command=dodaj_gol2)    
dugme2.pack(pady=10)

#tajmer
tajmer_label = tk.Label(prozor,text="0",font=("Arial",40,"bold"),bg="#1a1a2e",fg="#00ff88")
tajmer_label.pack(pady=50)

def tajmer():
    global sekunde
    sekunde = sekunde + 1
    minuti = sekunde // 60
    sek = sekunde % 60
    vreme = str(minuti) + ":" + str(sek)
    tajmer_label.config(text=vreme)
    prozor.after(1000,tajmer)

prozor.after(1000,tajmer)
prozor.mainloop()