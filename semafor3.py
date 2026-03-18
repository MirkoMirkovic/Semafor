import tkinter as tk

prozor = tk.Tk()
prozor.title("Semafor")
prozor.geometry("1000x800")
prozor.config(bg="#7C6438")

#Vreme i poeni
sekunde = 720
tajmer_radi = False
tim1_poeni = 0
tim2_poeni = 0

#LEVI FRAME - TIM1
frame_levo = tk.Frame(prozor, bg="#7C6438")
frame_levo.grid(row=0, column=0, padx=40, pady=30)

#Tim 1 labela
tim1_label = tk.Label(frame_levo,text="Partizan",font=("Arial",40,"bold"),bg="#1a1a2e",fg="white")
tim1_label.grid(row=0,column=0,columnspan=3)

#Tim 1 Rezultat
rezultat1 = tk.Label(frame_levo,text="0",font=("Arial",80,"bold"),bg="#7C6438",fg="#ffffff")
rezultat1.grid(row=1,column=0,columnspan=3,pady=15)

#funkcija za dodavanje poena tim 1
def T1_dp1():
    global tim1_poeni
    tim1_poeni = tim1_poeni + 1
    rezultat1.config(text=(tim1_poeni))

def T1_dp2():
    global tim1_poeni
    tim1_poeni = tim1_poeni + 2
    rezultat1.config(text=(tim1_poeni))

def T1_dp3():
    global tim1_poeni
    tim1_poeni = tim1_poeni + 3
    rezultat1.config(text=(tim1_poeni))

#Tim 1 Dugme za dodavanje
dugme1 = tk.Button(frame_levo,text="+1",font=("Arial",14,"bold"),bg="#4E4747",fg="white",padx=20,pady=10,command=T1_dp1)
dugme1.grid(row=2,column=0,padx=5,pady=3)

dugme2 = tk.Button(frame_levo,text="+2",font=("Arial",14,"bold"),bg="#4E4747",fg="white",padx=20,pady=10,command=T1_dp2)
dugme2.grid(row=2,column=1,padx=5,pady=3)

dugme3 = tk.Button(frame_levo,text="+3",font=("Arial",14,"bold"),bg="#4E4747",fg="white",padx=20,pady=10,command=T1_dp3)
dugme3.grid(row=2,column=2,padx=5,pady=3)

#Funkcija za oduzimanje poena
def T1_op1():
    global tim1_poeni
    if tim1_poeni > 0:
        tim1_poeni = tim1_poeni - 1
        rezultat1.config(text=(tim1_poeni))
def T1_op2():
    global tim1_poeni
    if tim1_poeni > 0:
        tim1_poeni = tim1_poeni - 2
        rezultat1.config(text=(tim1_poeni))
def T1_op3():
    global tim1_poeni
    if tim1_poeni > 0:
        tim1_poeni = tim1_poeni - 3
        rezultat1.config(text=(tim1_poeni))

#Dugme za oduzmanje poena
dugme4 = tk.Button(frame_levo,text="-1",font=("Arial",14,"bold"),bg="#2a2a2a",fg="white",padx=20,pady=10,command=T1_op1)
dugme4.grid(row=3,column=0,padx=5,pady=3)

dugme5 = tk.Button(frame_levo,text="-2",font=("Arial",14,"bold"),bg="#2a2a2a",fg="white",padx=20,pady=10,command=T1_op2)
dugme5.grid(row=3,column=1,padx=5,pady=3)

dugme6 = tk.Button(frame_levo,text="-3",font=("Arial",14,"bold"),bg="#2a2a2a",fg="white",padx=20,pady=10,command=T1_op3)
dugme6.grid(row=3,column=2,padx=5,pady=3)

#SREDNJI FRAME - TAJMER
frame_sredina = tk.Frame(prozor,bg="#1a1a2e")
frame_sredina.grid(row=0,column=1,pady=20)

#Labela za tajmer
tajmer_labela = tk.Label(frame_sredina,text="12:00",font=("Arial",50,"bold"),bg="#1a1a2e", fg="yellow")
tajmer_labela.grid(row=0,column=0,pady=20)

#Funkcija za tajmer
def tajmer():
    global sekunde
    if tajmer_radi:
        sekunde -= 1
        minuti = sekunde // 60
        sek = sekunde % 60
        vreme = str(minuti) + ":" +("0" if sek < 10 else "") + str(sek)
        tajmer_labela.config(text=(vreme))
        prozor.after(1000,tajmer)

def stop_start():
    global tajmer_radi
    if tajmer_radi:
        tajmer_radi = False
        ss_dugme.config(text="START")
    else:
        tajmer_radi = True
        ss_dugme.config(text="STOP")
        tajmer()

#Dugme za Stop/Start
ss_dugme = tk.Button(frame_sredina, text="START", font=("Arial", 14, "bold"), bg="#00ff88", fg="black", padx=20, pady=10, command=stop_start)
ss_dugme.grid(row=1, column=0, pady=10)

#DESNI FRMAE - TIM2
frame_desno = tk.Frame(prozor,bg="#7C6438")
frame_desno.grid(row=0, column=2, padx=30, pady=20)

#Labela za tim2
tim2_label = tk.Label(frame_desno, text="Crvena Zvezda", font=("Arial", 30, "bold"), bg="#1a1a2e", fg="white")
tim2_label.grid(row=0, column=0, columnspan=3)

#Labela za rezultat tim2
rezultat2 = tk.Label(frame_desno, text="0", font=("Arial", 80, "bold"), bg="#7C6438", fg="white")
rezultat2.grid(row=1, column=0, columnspan=3, pady=10)

#Funkcija za dodavanje poena
def T2_dp1():
    global tim2_poeni
    tim2_poeni += 1
    rezultat2.config(text=str(tim2_poeni))

def T2_dp2():
    global tim2_poeni
    tim2_poeni += 2
    rezultat2.config(text=str(tim2_poeni))

def T2_dp3():
    global tim2_poeni
    tim2_poeni += 3
    rezultat2.config(text=str(tim2_poeni))

#Funkcija za oduzimanje poena
def T2_op1():
    global tim2_poeni
    if tim2_poeni > 0:
        tim2_poeni -= 1
        rezultat2.config(text=str(tim2_poeni))

def T2_op2():
    global tim2_poeni
    if tim2_poeni > 1:
        tim2_poeni -= 2
        rezultat2.config(text=str(tim2_poeni))

def T2_op3():
    global tim2_poeni
    if tim2_poeni > 2:
        tim2_poeni -= 3
        rezultat2.config(text=str(tim2_poeni))

#Dugme za dodavanje poena
tk.Button(frame_desno, text="+1", font=("Arial", 14, "bold"), bg="#4E4747", fg="white", padx=15, pady=8, command=T2_dp1).grid(row=2, column=0, padx=5, pady=3)
tk.Button(frame_desno, text="+2", font=("Arial", 14, "bold"), bg="#4E4747", fg="white", padx=15, pady=8, command=T2_dp2).grid(row=2, column=1, padx=5, pady=3)
tk.Button(frame_desno, text="+3", font=("Arial", 14, "bold"), bg="#4E4747", fg="white", padx=15, pady=8, command=T2_dp3).grid(row=2, column=2, padx=5, pady=3)        

#Dugme za oduzimanje poena
tk.Button(frame_desno, text="-1", font=("Arial", 14, "bold"), bg="#2a2a2a", fg="white", padx=15, pady=8, command=T2_op1).grid(row=3, column=0, padx=5, pady=3)
tk.Button(frame_desno, text="-2", font=("Arial", 14, "bold"), bg="#2a2a2a", fg="white", padx=15, pady=8, command=T2_op2).grid(row=3, column=1, padx=5, pady=3)
tk.Button(frame_desno, text="-3", font=("Arial", 14, "bold"), bg="#2a2a2a", fg="white", padx=15, pady=8, command=T2_op3).grid(row=3, column=2, padx=5, pady=3)


prozor.mainloop()