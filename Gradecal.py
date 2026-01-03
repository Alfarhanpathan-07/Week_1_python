import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        m1 = int(entry1.get())
        m2 = int(entry2.get())
        m3 = int(entry3.get())

        if m1 < 0 or m2 < 0 or m3 < 0 or m1 > 100 or m2 > 100 or m3 > 100:
            messagebox.showerror("Error", "Marks should be between 0 and 100")
            return

        total = m1 + m2 + m3
        average = total / 3

        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 40:
            grade = "D"
        else:
            grade = "Fail"

        lbl_total.config(text=f"Total Marks: {total}")
        lbl_avg.config(text=f"Average Marks: {average:.2f}")
        lbl_grade.config(text=f"Grade: {grade}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# GUI window
root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("350x300")
root.resizable(False, False)

# Labels and Entries
tk.Label(root, text="Subject 1 Marks").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Subject 2 Marks").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

tk.Label(root, text="Subject 3 Marks").pack(pady=5)
entry3 = tk.Entry(root)
entry3.pack()

# Button
tk.Button(root, text="Calculate", command=calculate, bg="green", fg="white").pack(pady=15)

# Result Labels
lbl_total = tk.Label(root, text="Total Marks: ")
lbl_total.pack()

lbl_avg = tk.Label(root, text="Average Marks: ")
lbl_avg.pack()

lbl_grade = tk.Label(root, text="Grade: ")
lbl_grade.pack()

root.mainloop()
