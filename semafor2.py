import tkinter as tk

prozor = tk.Tk()
prozor.title("Semafor2")
prozor.geometry("1000x800")
prozor.config(bg="#1a1a2e")

#tim1 poeni
tim1_kos1 = 0
#tim1 poeni
tim2_kos1 = 0
#Vreme
sekunde = 0

#tim  1
tim1_label = tk.Label(prozor,text="Partizan",font=("Arial",40,"bold"),bg="#1a1a2e",fg="white")
tim1_label.grid(row=0,column=0)

rezultat1 = tk.Label(prozor,text="0",font=("Arial",60,"bold"),bg="#1a1a2e",fg="#00ff88")
rezultat1.grid(row=1,column=0)

def dodaj_kos1():
    global tim1_kos1
    tim1_kos1 = tim1_kos1 + 1
    rezultat1.config(text=str(tim1_kos1))

dugme1 = tk.Button(prozor,text="+1",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos1)
dugme1.grid(row=2,column=0)

def dodaj_kos2():
    global tim1_kos1
    tim1_kos1 = tim1_kos1 + 2
    rezultat1.config(text=str(tim1_kos1))

dugme2 = tk.Button(prozor,text="+2",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos2)
dugme2.grid(row=3,column=0)

def dodaj_kos3():
    global tim1_kos1
    tim1_kos1 = tim1_kos1 + 3
    rezultat1.config(text=str(tim1_kos1))

dugme3 = tk.Button(prozor,text="+3",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos3)
dugme3.grid(row=4,column=0)


#Tajmer
tajmer_label = tk.Label(prozor,text="0",font=("Arial",40,"bold"),bg="#1a1a2e",fg="#00ff88")
tajmer_label.grid(row=0,column=1)

def tajmer():
    global sekunde
    sekunde = sekunde + 1
    minuti = sekunde // 60
    sek = sekunde % 60
    vreme = str(minuti) + ":" + str(sek)
    tajmer_label.config(text=vreme)
    prozor.after(1000,tajmer)

#tim  2
tim2_label = tk.Label(prozor,text="Crvena Zvezda",font=("Arial",40,"bold"),bg="#1a1a2e",fg="white")
tim2_label.grid(row=0,column=2)   

rezultat2 = tk.Label(prozor,text="0",font=("Arial",60,"bold"),bg="#1a1a2e",fg="#00ff88")
rezultat2.grid(row=1,column=2)

def dodaj_kos4():
    global tim2_kos1
    tim2_kos1 = tim2_kos1 + 1
    rezultat2.config(text=str(tim2_kos1))

dugme4 = tk.Button(prozor,text="+1",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos4)
dugme4.grid(row=2,column=2)

def dodaj_kos5():
    global tim2_kos1
    tim2_kos1 = tim2_kos1 + 2
    rezultat2.config(text=str(tim2_kos1))

dugme5 = tk.Button(prozor,text="+2",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos5)
dugme5.grid(row=3,column=2)

def dodaj_kos6():
    global tim2_kos1
    tim2_kos1 = tim2_kos1 + 3
    rezultat2.config(text=str(tim2_kos1))

dugme6 = tk.Button(prozor,text="+3",font=("Arial",14,"bold"),bg="#00ff88",fg="black",padx=20,pady=10,command=dodaj_kos6)
dugme6.grid(row=4,column=2)

prozor.after(1000,tajmer)
prozor.mainloop()
