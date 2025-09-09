# Today's goal: Restaurant app with Tkinter

from datetime import datetime 
import tkinter as tk
from tkinter import filedialog, messagebox
# Initialize the main application window
app = tk.Tk()
# App configurations
app.geometry("1020x630+100+100") # Window size and position
app.title("Restaurant Facturing App") # App title
app.resizable(False, False) # Fixed window size
app.config(bg="#252525") # Dark background

# Configure grid weights for resizing (must be after frames are defined)

# Superior Frame
superior_frame = tk.Frame(app, bd=1, relief="flat", bg="#1f1f1f")
superior_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
# Title Label
title_label = tk.Label(superior_frame, text="Restaurant Facturing App", fg="#00ff00", bg="#1f1f1f", font=("Arial", 24, "bold"))
title_label.grid(row=0, column=0, sticky="w", padx=(10, 0))

# Date Label (right-aligned)
today = datetime.now().strftime("%Y-%m-%d")
date_label = tk.Label(superior_frame, text=today, fg="#00ff00", bg="#1f1f1f", font=("Arial", 24))
date_label.grid(row=0, column=1, sticky="e", padx=(0, 10))

# Configure grid columns for superior_frame
superior_frame.grid_columnconfigure(0, weight=1)
superior_frame.grid_columnconfigure(1, weight=0)
date_label.grid(row=0, column=1,)

# Left Frame
# - Cost Frame
# - Menu Frame
# -- Food Frame
# -- Drink Frame
# -- Dessert Frame
# Right Frame
# - Calculator Frame
# - Receipt Frame
# - Buttons Frame

# Left Frame
left_frame = tk.Frame(app, bd=1, relief="flat", bg="#2b2b2b")
left_frame.grid(row=1, column=0, sticky="nsew", padx=(10, 5), pady=10)
# Cost Frame
cost_frame = tk.Frame(left_frame, bd=1, relief="flat", bg="#2b2b2b")
cost_frame.grid(row=1, column=0, sticky="ew", pady=(10, 0))
# Menu Frame
menu_frame = tk.Frame(left_frame, bd=1, relief="flat", bg="#2b2b2b")
menu_frame.grid(row=0, column=0, sticky="nsew", columnspan=1)
# Food Frame
food_frame = tk.LabelFrame(menu_frame, text="Food", fg="#00ff00", bg="#2b2b2b", font=("Arial", 12, "bold"))
food_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
# Drink Frame
drink_frame = tk.LabelFrame(menu_frame, text="Drink", fg="#00ff00", bg="#2b2b2b", font=("Arial", 12, "bold"))
drink_frame.grid(row=0, column=1, sticky="nsew", padx=5)
# Dessert Frame
dessert_frame = tk.LabelFrame(menu_frame, text="Dessert", fg="#00ff00", bg="#2b2b2b", font=("Arial", 12, "bold"))
dessert_frame.grid(row=0, column=2, sticky="nsew", padx=(5, 0))

# Right Frame
right_frame = tk.Frame(app, bd=1, relief="flat", bg="#2b2b2b")
right_frame.grid(row=1, column=1, sticky="nsew", padx=(5, 10), pady=10)
# Calculator Frame
calculator_frame = tk.Frame(right_frame, bd=1, relief="flat", bg="#2b2b2b")
calculator_frame.grid(row=0, column=0, sticky="ew", pady=(0, 5))
# Receipt Frame
receipt_frame = tk.Frame(right_frame, bd=1, relief="flat", bg="#2b2b2b")
receipt_frame.grid(row=1, column=0, sticky="nsew", pady=5)
# Buttons Frame
buttons_frame = tk.Frame(right_frame, bd=1, relief="flat", bg="#2b2b2b")
buttons_frame.grid(row=2, column=0, sticky="ew")

# Configure grid weights for resizing (must be after frames are defined)
app.grid_rowconfigure(1, weight=1) # Left and Right frames row
app.grid_columnconfigure(0, weight=1) # Left frame column
app.grid_columnconfigure(1, weight=1) # Right frame column
left_frame.grid_rowconfigure(0, weight=1) # Menu frame
left_frame.grid_rowconfigure(1, weight=0) # Cost frame
left_frame.grid_columnconfigure(0, weight=1) # Single column
right_frame.grid_rowconfigure(0, weight=0) # Calculator frame
right_frame.grid_rowconfigure(1, weight=1) # Receipt frame
right_frame.grid_rowconfigure(2, weight=0) # Buttons frame
right_frame.grid_columnconfigure(0, weight=1) # Single column
menu_frame.grid_columnconfigure(0, weight=1) # Food frame
menu_frame.grid_columnconfigure(1, weight=1) # Drink frame
menu_frame.grid_columnconfigure(2, weight=1) # Dessert frame
menu_frame.grid_rowconfigure(0, weight=1) # Single row
calculator_frame.grid_columnconfigure((0,1,2,3), weight=1) # Calculator buttons
calculator_frame.grid_rowconfigure((0,1,2,3,4), weight=1) # Calculator buttons

# Food Items
food_items = [
    ("Burger", 5.99),
    ("Pizza", 8.99),
    ("Pasta", 7.49),
    ("Salad", 4.99),
    ("Fries", 2.99)
]
# Drink Items
drink_items = [
    ("Water", 1.00),
    ("Soda", 1.50),
    ("Juice", 2.00),
    ("Coffee", 2.50),
    ("Tea", 2.00)
]
# Dessert Items
dessert_items = [
    ("Ice Cream", 3.99),
    ("Cake", 4.49),
    ("Pie", 3.49),
    ("Pudding", 2.99),
    ("Fruit", 2.49)
]

# Function to create menu items
def create_menu_items(frame, items): # returns list of (IntVar, price), list of (Checkbutton, Entry), list of item names
    vars = [] # To hold the IntVar for each item
    item_frame = [] # To hold the checkbox and entry for each item
    item_text = [] # To hold the item names
    for item, price in items:
        # Create a checkbox for each item
        var = tk.IntVar() # Variable to track checkbox state
        chk = tk.Checkbutton(frame, text=f"{item} - ${price:.2f}", variable=var, fg="#00ff00", bg="#2b2b2b", font=("Arial", 10)) # Create checkbox
        # chk.pack(anchor="w") # Pack checkbox to the frame
        chk.grid(sticky="w", padx=5, pady=2)
        vars.append((var, price)) # Append variable and price to the list
        # Create entry for quantity
        qty = tk.Entry(frame, width=5, state="disabled", font=("Arial", 10), textvariable=tk.StringVar(value="0")) # Create entry
        # qty.pack(anchor="e", padx=5, pady=2) # Pack entry to the frame
        qty.grid(row=len(vars)-1, column=1, padx=5, pady=2) # Place entry next to checkbox
        item_frame.append((chk, qty)) # Append checkbox and entry to the list
        item_text.append(item) # Append item name to the list
    return vars, item_frame, item_text
# Create menu items
food_vars, drink_vars, dessert_vars = create_menu_items(food_frame, food_items), create_menu_items(drink_frame, drink_items), create_menu_items(dessert_frame, dessert_items)

# Cost Labels and Entries
cost_labels = ["Cost of Food", "Cost of Drink", "Cost of Dessert", "Subtotal", "Tax", "Total"]
cost_vars = [tk.StringVar(value="0.00") for _ in cost_labels]
for i, label in enumerate(cost_labels):
    if i < 3:
        lbl = tk.Label(cost_frame, text=label, fg="#00ff00", bg="#2b2b2b", font=("Arial", 10))
        lbl.grid(row=i, column=0, padx=5, pady=2, sticky="w")
        ent = tk.Entry(cost_frame, textvariable=cost_vars[i], state="readonly", font=("Arial", 10), width=10)
        ent.grid(row=i, column=1, padx=5, pady=2)
    else:
        lbl = tk.Label(cost_frame, text=label, fg="#00ff00", bg="#2b2b2b", font=("Arial", 10))
        lbl.grid(row=i-3, column=2, padx=5, pady=2, sticky="w")
        ent = tk.Entry(cost_frame, textvariable=cost_vars[i], state="readonly", font=("Arial", 10), width=10)
        ent.grid(row=i-3, column=3, padx=5, pady=2)

buttons = ['Total', 'Receipt', 'Save', 'Reset']

# Function to create buttons
def create_buttons(frame, buttons):
    btns = []
    for i, btn in enumerate(buttons):
        button = tk.Button(frame, text=btn, fg="#00ff00", bg="#3c3c3c", font=("Arial", 10), width=10)
        button.grid(row=0, column=i, padx=5, pady=5)
        btns.append(button)
    return btns
# Create buttons
button_widgets = create_buttons(buttons_frame, buttons)

# Receipt Text Area
receipt_text = tk.Text(receipt_frame, width=40, height=20, bg="#1f1f1f", fg="#00ff00", font=("Consolas", 11), borderwidth=0, relief="flat")
receipt_text.pack(fill="both", expand=True, padx=5, pady=5)

# Calculator Display
calculator_entry = tk.Entry(calculator_frame, font=("Arial", 20), justify="center", state="readonly")
calculator_entry.grid(row=0, column=0, columnspan=4, sticky="ew", padx=3, pady=3)
calc_buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+',
    'Del', '.', '(', ')'
]
# Function to create calculator buttons
def create_calculator_buttons(frame, buttons):
    btns = []
    for i, btn in enumerate(buttons):
        button = tk.Button(frame, text=btn, fg="#00ff00", bg="#3c3c3c", font=("Arial", 10), width=8, height=2)
        # print(f"Placing button '{btn}' at row {1 + i // 4}, column {i % 4}")  # Debug statement
        button.grid(row=1 + i // 4, column=i % 4, padx=2, pady=2, sticky="nsew") 
        btns.append(button)
    return btns
# Create calculator buttons
calc_button_widgets = create_calculator_buttons(calculator_frame, calc_buttons)
result_displayed = False

# Operational Logic
def click_on_button(value):
    global result_displayed
    current = calculator_entry.get()
    if value == 'C':
        calculator_entry.config(state="normal")
        calculator_entry.delete(0, tk.END)
        calculator_entry.config(state="readonly")
    elif value == 'Del':
        calculator_entry.config(state="normal")
        calculator_entry.delete(len(current)-1, tk.END)
        calculator_entry.config(state="readonly")
    elif value == '=':
        try:
            result = str(eval(current))
            calculator_entry.config(state="normal")
            calculator_entry.delete(0, tk.END)
            calculator_entry.insert(0, result)
            calculator_entry.config(state="readonly")
            result_displayed = True
        except Exception as e:
            calculator_entry.config(state="normal")
            calculator_entry.delete(0, tk.END)
            calculator_entry.insert(0, "Error")
            calculator_entry.config(state="readonly")
            result_displayed = True
    else:
        if result_displayed:
            calculator_entry.config(state="normal")
            calculator_entry.delete(0, tk.END)
            result_displayed = False
        calculator_entry.config(state="normal")
        calculator_entry.insert(tk.END, value)
        calculator_entry.config(state="readonly")
        
# Function to enable/disable entry based on checkbox state
def toggle_entry_state(var, entry):
    if var.get() == 1:
        entry.config(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, "1")
    else:
        entry.delete(0, tk.END)
        entry.insert(0, "0")
        entry.config(state="disabled")

# Bind checkboxes to toggle entry state
for (var, price), (chk, qty) in zip(food_vars[0], food_vars[1]):
    chk.config(command=lambda v=var, e=qty: toggle_entry_state(v, e))
for (var, price), (chk, qty) in zip(drink_vars[0], drink_vars[1]):
    chk.config(command=lambda v=var, e=qty: toggle_entry_state(v, e))
for (var, price), (chk, qty) in zip(dessert_vars[0], dessert_vars[1]):
    chk.config(command=lambda v=var, e=qty: toggle_entry_state(v, e))

def debug_vars():
    print("--- Debugging Variables ---")
    print("Food Vars:")
    for (var, price), (chk, qty), name in zip(food_vars[0], food_vars[1], food_vars[2]):
        print(f"{name}: Var={var.get()}, Price={price}, Qty Entry={qty.get()}")
    print("Drink Vars:")
    for (var, price), (chk, qty), name in zip(drink_vars[0], drink_vars[1], drink_vars[2]):
        print(f"{name}: Var={var.get()}, Price={price}, Qty Entry={qty.get()}")
    print("Dessert Vars:")
    for (var, price), (chk, qty), name in zip(dessert_vars[0], dessert_vars[1], dessert_vars[2]):
        print(f"{name}: Var={var.get()}, Price={price}, Qty Entry={qty.get()}")
        
def calculate_total():
    # Calculate costs
    # debug_vars()

    # Calculate food, drink, dessert costs
    food_cost = sum(float(qty.get()) * price for (var, price), (chk, qty) in zip(food_vars[0], food_vars[1]))
    drink_cost = sum(float(qty.get()) * price for (var, price), (chk, qty) in zip(drink_vars[0], drink_vars[1]))
    dessert_cost = sum(float(qty.get()) * price for (var, price), (chk, qty) in zip(dessert_vars[0], dessert_vars[1]))
    # Calculate subtotal, tax, total
    subtotal = food_cost + drink_cost + dessert_cost
    tax = subtotal * 0.07 # Assuming 7% tax
    total = subtotal + tax
    # Update cost entries
    cost_vars[0].set(f"{food_cost:.2f}")
    cost_vars[1].set(f"{drink_cost:.2f}")
    cost_vars[2].set(f"{dessert_cost:.2f}")
    cost_vars[3].set(f"{subtotal:.2f}")
    cost_vars[4].set(f"{tax:.2f}")
    cost_vars[5].set(f"{total:.2f}")

def generate_receipt():
    receipt_text.delete(1.0, tk.END)
    receipt_text.insert(tk.END, "Receipt\n")
    receipt_text.insert(tk.END, f"Date: {today}\n")
    receipt_text.insert(tk.END, "-"*30 + "\n")
    receipt_text.insert(tk.END, "Items:\n")
    for (var, price), (chk, qty), name in zip(food_vars[0], food_vars[1], food_vars[2]):
        if var.get() > 0:
            receipt_text.insert(tk.END, f"{name} x {qty.get()} = ${float(qty.get()) * price:.2f}\n")
    for (var, price), (chk, qty), name in zip(drink_vars[0], drink_vars[1], drink_vars[2]):
        if var.get() > 0:
            receipt_text.insert(tk.END, f"{name} x {qty.get()} = ${float(qty.get()) * price:.2f}\n")
    for (var, price), (chk, qty), name in zip(dessert_vars[0], dessert_vars[1], dessert_vars[2]):
        if var.get() > 0:
            receipt_text.insert(tk.END, f"{name} x {qty.get()} = ${float(qty.get()) * price:.2f}\n")
    receipt_text.insert(tk.END, "-"*30 + "\n")
    receipt_text.insert(tk.END, f"Subtotal: ${cost_vars[3].get()}\n")
    receipt_text.insert(tk.END, f"Tax: ${cost_vars[4].get()}\n")
    receipt_text.insert(tk.END, f"Total: ${cost_vars[5].get()}\n")
    receipt_text.insert(tk.END, "-"*30 + "\n")
    receipt_text.insert(tk.END, "Thank you for dining with us!\n")

def reset_app():
    # Reset all checkboxes and entries
    for (var, price), (chk, qty) in zip(food_vars[0], food_vars[1]):
        var.set(0)
        chk.deselect()
        qty.delete(0, tk.END)
        qty.insert(0, "0")
        qty.config(state="disabled")
    for (var, price), (chk, qty) in zip(drink_vars[0], drink_vars[1]):
        var.set(0)
        chk.deselect()
        qty.delete(0, tk.END)
        qty.insert(0, "0")
        qty.config(state="disabled")
    for (var, price), (chk, qty) in zip(dessert_vars[0], dessert_vars[1]):
        var.set(0)
        chk.deselect()
        qty.delete(0, tk.END)
        qty.insert(0, "0")
        qty.config(state="disabled")
    # Reset cost entries
    for var in cost_vars:
        var.set("0.00")
    # Clear receipt
    receipt_text.delete(1.0, tk.END)
    # Clear calculator
    calculator_entry.config(state="normal")
    calculator_entry.delete(0, tk.END)
    calculator_entry.config(state="readonly")
    # global result_displayed # Not necessary but for clarity
    # result_displayed = False

def save_receipt():
    # Save receipt to a text file
    receipt_content = receipt_text.get(1.0, tk.END)
    if receipt_content.strip() == "":
        print("No receipt to save.")
        return
    # filename = f"receipt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    # with open(filename, "w") as file:
    #     file.write(receipt_content)
    # print(f"Receipt saved as {filename}")
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if file_path:
        try:
            with open(file_path, "w") as file:
                file.write(receipt_content)
            messagebox.showinfo("Save Receipt", f"Receipt saved as {file_path}")
        except Exception as e:
            messagebox.showerror("Save Receipt", f"Failed to save receipt: {e}")

    

# Bind button actions
button_widgets[0].config(command=calculate_total) # Total
button_widgets[1].config(command=generate_receipt) # Receipt
button_widgets[2].config(command=save_receipt) # Save
button_widgets[3].config(command=reset_app) # Reset

# Bind calculator buttons
for button in calc_button_widgets:
    button.config(command=lambda b=button: click_on_button(b.cget("text")))

# Keep the app running
app.mainloop()
