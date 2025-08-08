import tkinter as tk
from tkinter import messagebox, ttk
import pickle

# --- Business Logic Layer ---
cus_id_list = []
cus_name_list = []
cus_age_list = []
cus_mob_list = []

def addCustomer(cus_id, cus_name, cus_age, cus_mob):
    cus_id_list.append(cus_id)
    cus_name_list.append(cus_name)
    cus_age_list.append(cus_age)
    cus_mob_list.append(cus_mob)

def searchCustomer(cus_id):
    return cus_id_list.index(cus_id)

def deleteCustomer(cus_id):
    i = cus_id_list.index(cus_id)
    cus_id_list.pop(i)
    cus_name_list.pop(i)
    cus_age_list.pop(i)
    cus_mob_list.pop(i)

def modifyCustomer(cus_id, cus_name, cus_age, cus_mob):
    i = cus_id_list.index(cus_id)
    cus_name_list[i] = cus_name
    cus_age_list[i] = cus_age
    cus_mob_list[i] = cus_mob

def savetoPickle():
    with open("D:/temp/cms.txt", "wb") as f:
        pickle.dump([cus_id_list, cus_name_list, cus_age_list, cus_mob_list], f)

def loadfromPickle():
    with open("D:/temp/cms.txt", "rb") as f:
        data = pickle.load(f)
        cus_id_list.extend(data[0])
        cus_name_list.extend(data[1])
        cus_age_list.extend(data[2])
        cus_mob_list.extend(data[3])

# --- GUI Layer ---
def add_customer_gui():
    cid = entry_id.get()
    name = entry_name.get()
    age = entry_age.get()
    mob = entry_mob.get()
    if cid and name and age and mob:
        addCustomer(cid, name, age, mob)
        messagebox.showinfo("Success", "Customer added successfully.")
        clear_fields()
    else:
        messagebox.showwarning("Input Error", "Please fill all fields.")

def search_customer_gui():
    cid = entry_id.get()
    if cid in cus_id_list:
        i = searchCustomer(cid)
        entry_name.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_mob.delete(0, tk.END)
        entry_name.insert(0, cus_name_list[i])
        entry_age.insert(0, cus_age_list[i])
        entry_mob.insert(0, cus_mob_list[i])
        messagebox.showinfo("Found", f"Customer {cid} found.")
    else:
        messagebox.showerror("Not Found", "Customer ID not found.")

def delete_customer_gui():
    cid = entry_id.get()
    if cid in cus_id_list:
        deleteCustomer(cid)
        messagebox.showinfo("Deleted", "Customer deleted.")
        clear_fields()
    else:
        messagebox.showerror("Not Found", "Customer ID not found.")

def modify_customer_gui():
    cid = entry_id.get()
    name = entry_name.get()
    age = entry_age.get()
    mob = entry_mob.get()
    if cid in cus_id_list:
        modifyCustomer(cid, name, age, mob)
        messagebox.showinfo("Updated", "Customer details updated.")
        clear_fields()
    else:
        messagebox.showerror("Not Found", "Customer ID not found.")

def display_customers_gui():
    display_win = tk.Toplevel(root)
    display_win.title("All Customers")
    display_win.geometry("600x400")
    display_win.configure(bg="#f7f7f7")

    text = tk.Text(display_win, font=("Arial", 11), wrap=tk.WORD)
    text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    scrollbar = tk.Scrollbar(text)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    text.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=text.yview)

    for i in range(len(cus_id_list)):
        cust_info = f"ID: {cus_id_list[i]}\nName: {cus_name_list[i]}\nAge: {cus_age_list[i]}\nMobile: {cus_mob_list[i]}\n{'-'*50}\n"
        text.insert(tk.END, cust_info)

def save_data_gui():
    savetoPickle()
    messagebox.showinfo("Saved", "Data saved to file.")

def load_data_gui():
    loadfromPickle()
    messagebox.showinfo("Loaded", "Data loaded from file.")

def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_mob.delete(0, tk.END)

# --- Main Window ---
root = tk.Tk()
root.title("Kartik's Customer Management System")
root.geometry("550x600")
root.configure(bg="#eaf6f6")

# Fonts
font_style = ("Arial", 12)
heading_style = ("Arial", 16, "bold")

# --- Heading ---
tk.Label(root, text="Customer Management System", bg="#eaf6f6", font=heading_style).pack(pady=15)

# --- Form Frame ---
form_frame = tk.LabelFrame(root, text="Enter Customer Details", font=("Arial", 13, "bold"), padx=20, pady=20, bg="#f0ffff", bd=2, relief=tk.GROOVE)
form_frame.pack(padx=20, pady=10, fill="both")

tk.Label(form_frame, text="Customer ID:", font=font_style, bg="#f0ffff").grid(row=0, column=0, sticky="e", pady=5)
entry_id = tk.Entry(form_frame, font=font_style, width=30)
entry_id.grid(row=0, column=1, pady=5)

tk.Label(form_frame, text="Customer Name:", font=font_style, bg="#f0ffff").grid(row=1, column=0, sticky="e", pady=5)
entry_name = tk.Entry(form_frame, font=font_style, width=30)
entry_name.grid(row=1, column=1, pady=5)

tk.Label(form_frame, text="Customer Age:", font=font_style, bg="#f0ffff").grid(row=2, column=0, sticky="e", pady=5)
entry_age = tk.Entry(form_frame, font=font_style, width=30)
entry_age.grid(row=2, column=1, pady=5)

tk.Label(form_frame, text="Customer Mobile:", font=font_style, bg="#f0ffff").grid(row=3, column=0, sticky="e", pady=5)
entry_mob = tk.Entry(form_frame, font=font_style, width=30)
entry_mob.grid(row=3, column=1, pady=5)

# --- Buttons Frame ---
btn_frame = tk.Frame(root, bg="#eaf6f6")
btn_frame.pack(pady=10)

btns = [
    ("➕ Add", add_customer_gui),
    ("🔍 Search", search_customer_gui),
    ("✏️ Modify", modify_customer_gui),
    ("❌ Delete", delete_customer_gui),
    ("📄 Display All", display_customers_gui),
    ("💾 Save", save_data_gui),
    ("📂 Load", load_data_gui),
    ("🚪 Exit", root.quit)
]

for i, (label, command) in enumerate(btns):
    tk.Button(btn_frame, text=label, font=font_style, width=12, command=command, bg="#dff9fb").grid(row=i // 2, column=i % 2, padx=10, pady=8)

root.mainloop()
