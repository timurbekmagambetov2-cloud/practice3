import tkinter as tk
from tkinter import messagebox


class Product:
    def __init__(self, code: str, name: str, quantity: int):
        self.code = code
        self.name = name
        self.quantity = quantity

    def __str__(self):
        return f"[{self.code}] {self.name} — қалдық: {self.quantity} дана"


class Warehouse:
    def __init__(self):
        self.products = {}

    def add_product(self, code: str, name: str, quantity: int):
        self.products[code] = Product(code, name, quantity)

    def incoming(self, code: str, amount: int):
        if code not in self.products:
            return False, f"{code} коды бар тауар табылмады."
        if amount <= 0:
            return False, "Кіріс саны 0-ден үлкен болуы керек."
        self.products[code].quantity += amount
        return True, f"Кіріс: {self.products[code].name} +{amount} дана (қалдық: {self.products[code].quantity})"

    def outgoing(self, code: str, amount: int):
        if code not in self.products:
            return False, f"{code} коды бар тауар табылмады."
        if amount <= 0:
            return False, "Шығыс саны 0-ден үлкен болуы керек."
        if amount > self.products[code].quantity:

            return False, f"Шектеу [main]: {self.products[code].name} қалдықтан аспайды! Қалдық: {self.products[code].quantity}"

            return False, f"Қалдық жетпейді: {self.products[code].name} қалдығы жеткіліксіз! Қолда бары: {self.products[code].quantity}"

        self.products[code].quantity -= amount
        return True, f"Шығыс жасалды: {self.products[code].name} -{amount} дана (қалдық: {self.products[code].quantity})"

    def get_all_lines(self):
        return [str(p) for p in self.products.values()]


class WarehouseApp:
    def __init__(self, root: tk.Tk, warehouse: Warehouse):
        self.root = root
        self.warehouse = warehouse
        self.root.title("Қойма есебі — 5-нұсқа")
        self.root.geometry("500x430")
        self.root.resizable(False, False)

        tk.Label(root, text="Қойма есебі (5-нұсқа)", font=("Arial", 14, "bold")).pack(pady=10)

        self.listbox = tk.Listbox(root, width=62, height=7, font=("Arial", 10))
        self.listbox.pack(padx=15, pady=5)

        controls = tk.Frame(root)
        controls.pack(pady=8)

        tk.Label(controls, text="Саны:", font=("Arial", 10)).grid(row=0, column=0, padx=5)
        self.amount_entry = tk.Entry(controls, width=10, font=("Arial", 10))
        self.amount_entry.insert(0, "5")
        self.amount_entry.grid(row=0, column=1, padx=5)

        tk.Button(controls, text="Кіріс (+)", width=12, bg="#d4edda", command=self.on_incoming).grid(row=0, column=2, padx=5)
        tk.Button(controls, text="Шығыс (-)", width=12, bg="#f8d7da", command=self.on_outgoing).grid(row=0, column=3, padx=5)

        tk.Label(root, text="Операциялар тарихы:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(6, 2))
        self.log_box = tk.Listbox(root, width=62, height=7, font=("Arial", 9))
        self.log_box.pack(padx=15, pady=5)

        self.refresh_products()
        if self.listbox.size() > 0:
            self.listbox.select_set(0)

    def get_selected_code(self):
        sel = self.listbox.curselection()
        if not sel:
            messagebox.showwarning("Ескерту", "Алдымен тізімнен тауарды таңдаңыз.")
            return None
        line = self.listbox.get(sel[0])
        return line.split("]")[0].replace("[", "").strip()

    def get_amount(self):
        raw = self.amount_entry.get().strip()
        if not raw.isdigit():
            messagebox.showerror("Қате", "Санды бүтін оң сан түрінде енгізіңіз.")
            return None
        return int(raw)

    def refresh_products(self):
        sel = self.listbox.curselection()
        idx = sel[0] if sel else 0
        self.listbox.delete(0, tk.END)
        for line in self.warehouse.get_all_lines():
            self.listbox.insert(tk.END, line)
        if self.listbox.size() > 0:
            self.listbox.select_set(min(idx, self.listbox.size() - 1))

    def add_log(self, text: str):
        self.log_box.insert(0, text)

    def on_incoming(self):
        code = self.get_selected_code()
        amount = self.get_amount()
        if code is None or amount is None:
            return
        ok, msg = self.warehouse.incoming(code, amount)
        self.refresh_products()
        self.add_log(msg)
        if not ok:
            messagebox.showwarning("Кіріс қатесі", msg)

    def on_outgoing(self):
        code = self.get_selected_code()
        amount = self.get_amount()
        if code is None or amount is None:
            return
        ok, msg = self.warehouse.outgoing(code, amount)
        self.refresh_products()
        self.add_log(msg)
        if not ok:
            messagebox.showerror("Шығыс шектеуі", msg)


if __name__ == "__main__":
    wh = Warehouse()
    wh.add_product("A001", "Ноутбук", 10)
    wh.add_product("A002", "Тышқан", 25)
    wh.add_product("A003", "Пернетақта", 15)

    root = tk.Tk()
    app = WarehouseApp(root, wh)
    root.mainloop()