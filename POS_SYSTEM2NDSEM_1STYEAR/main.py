import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("POINT OF SALE SYSTEM")
root.geometry("800x600")

products = [
    {"name": "apple", "price": 10.00},
    {"name": "banana", "price": 15.00},
    {"name": "orange", "price": 20.00},
    {"name": "grape", "price": 25.00},
    {"name": "watermelon", "price": 30.00}
]   

cart = []
left_frame = tk.Frame(root, bg="lightgray", width=400)
left_frame.pack(side="left", fill="y")

order_label = tk.Label(left_frame, text="ORDER SUMMARY", font=("Arial", 16), bg="lightgray")
order_label.pack(pady=10)

order_list_frame = tk.Frame(left_frame, bg="gray")
order_list_frame.pack(fill="both", expand=True)
order_canvas = tk.Canvas(order_list_frame, bg="lightgray", height=300)
order_scrollbar = tk.Scrollbar(order_list_frame, orient="vertical", command=order_canvas.yview)

order_inner_frame = tk.Frame(order_canvas, bg="lightgray")

order_canvas.create_window((0, 0), window=order_inner_frame, anchor="nw")
order_canvas.configure(yscrollcommand=order_scrollbar.set)

order_canvas.pack(side="left", fill="both", expand=True)
order_scrollbar.pack(side="right", fill="y")

order_inner_frame.bind(
    "<Configure>",
    lambda e: order_canvas.configure(scrollregion=order_canvas.bbox("all"))
)


total_label = tk.Label(left_frame, text="Total: $0.00", font=("Arial", 14), bg="lightgray")
total_label.pack(pady=10)

right_frame = tk.Frame(root, bg="white")
right_frame.pack(side="right", fill="both", expand=True)

products_label = tk.Label(root, text="PRODUCTS", font=("Arial", 16), bg="lightgray")
products_label.pack(pady=10)



root.mainloop()