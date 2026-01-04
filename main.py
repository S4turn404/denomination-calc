import tkinter as tk 
from tkinter import messagebox

def calculate_denominations():
    try:
        amount=int(entry_amount.get())
        if amount<=0:
            raise ValueError
        denominations=[1000,500,200,100,50,20,10,5,2,1]
        result_text.delete(1.0,tk.END)
        for note in denominations:
            count=amount//note
            if count>0:
                result_text.insert(tk.END,f"${note} x {count}\n")
                amount%=note
    except ValueError:
        messagebox.showerror("Invalid Input","Please Enter a Valid Poistive Number")

window=tk.Tk()
window.title("Denomination Calculator")
window.geometry("300x500")

tk.Label(window,text="Denomination Calculator").pack(pady=10)
tk.Label(window,text="Enter Amount ($): ").pack()
entry_amount=tk.Entry(window,width=20)
entry_amount.pack(pady=5)
tk.Button(window,text="Calculate",command=calculate_denominations).pack(pady=10)
result_text=tk.Text(window,height=10,width=10)
result_text.pack(pady=5)
window.mainloop()