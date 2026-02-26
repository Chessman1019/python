import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

FILE_NAME = "data.json"


# ---------- FUNCIONES DE DATOS ----------
def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# ---------- APP ----------
class ExpenseApp:

    def __init__(self, root):
        self.root = root
        self.root.title("💰 Control de Gastos PRO")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        self.data = load_data()

        self.create_widgets()
        self.refresh_table()

    def create_widgets(self):
        # Frame superior
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Monto").grid(row=0, column=0)
        self.amount_entry = tk.Entry(top_frame)
        self.amount_entry.grid(row=0, column=1)

        tk.Label(top_frame, text="Categoría").grid(row=0, column=2)
        self.category_entry = tk.Entry(top_frame)
        self.category_entry.grid(row=0, column=3)

        tk.Label(top_frame, text="Descripción").grid(row=0, column=4)
        self.desc_entry = tk.Entry(top_frame)
        self.desc_entry.grid(row=0, column=5)

        tk.Button(top_frame, text="Agregar Ingreso",
                  command=lambda: self.add_transaction("ingreso"),
                  bg="green", fg="white").grid(row=1, column=1, pady=5)

        tk.Button(top_frame, text="Agregar Gasto",
                  command=lambda: self.add_transaction("gasto"),
                  bg="red", fg="white").grid(row=1, column=3, pady=5)

        tk.Button(top_frame, text="Ver Balance",
                  command=self.show_balance).grid(row=1, column=5)

        # Tabla
        columns = ("Fecha", "Tipo", "Monto", "Categoría", "Descripción")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140)

        self.tree.pack(fill="both", expand=True, pady=10)

    def add_transaction(self, type_):
        try:
            amount = float(self.amount_entry.get())
            category = self.category_entry.get()
            description = self.desc_entry.get()

            if category == "" or description == "":
                messagebox.showerror("Error", "Complete todos los campos")
                return

            transaction = {
                "type": type_,
                "amount": amount,
                "category": category,
                "description": description,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            self.data.append(transaction)
            save_data(self.data)
            self.refresh_table()
            self.clear_fields()

        except ValueError:
            messagebox.showerror("Error", "Monto inválido")

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for t in self.data:
            self.tree.insert("", "end", values=(
                t["date"],
                t["type"],
                f"S/. {t['amount']}",
                t["category"],
                t["description"]
            ))

    def show_balance(self):
        income = sum(t["amount"] for t in self.data if t["type"] == "ingreso")
        expense = sum(t["amount"] for t in self.data if t["type"] == "gasto")

        messagebox.showinfo(
            "Balance",
            f"Ingresos: S/. {income:.2f}\n"
            f"Gastos: S/. {expense:.2f}\n"
            f"Balance: S/. {income - expense:.2f}"
        )

    def clear_fields(self):
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)


# ---------- EJECUCIÓN ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseApp(root)
    root.mainloop()