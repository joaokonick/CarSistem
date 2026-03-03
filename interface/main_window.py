import tkinter as tk
from tkinter import messagebox
from controllers.service_controller import register_maintenance, list_maintenance

def on_register():
    plate = entry_plate.get()
    model = entry_model.get()
    date = entry_date.get()
    description = entry_description.get()

    if not plate or not model or not date or not description:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    register_maintenance(plate, model, date, description)
    messagebox.showinfo("Sucesso", "Manutenção registrada com sucesso!")

    # Limpa os campos
    entry_plate.delete(0, tk.END)
    entry_model.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    entry_description.delete(0, tk.END)

    update_display()

def update_display():
    records = list_maintenance()
    text_display.delete("1.0", tk.END)
    for i, record in enumerate(records, start=1):
        plate = record.get('plate', 'SEM PLACA')
        model = record.get('model', 'SEM MODELO')
        date = record.get('date', 'SEM DATA')
        description = record.get('description', 'SEM DESCRIÇÃO')
        text_display.insert(tk.END, f"{i}. {record['plate']} - {record['model']} - {record['date']} - {record['description']}\n")

def start_app():
    global entry_plate, entry_model, entry_date, entry_description, text_display

    root = tk.Tk()
    root.title("Car Maintenance System")
    root.geometry("550x450")

    # Campo: Plate
    tk.Label(root, text="Plate:").pack(pady=(10,0))
    entry_plate = tk.Entry(root)
    entry_plate.pack()

    # Campo: Model
    tk.Label(root, text="Model:").pack(pady=(10,0))
    entry_model = tk.Entry(root)
    entry_model.pack()

    # Campo: Date
    tk.Label(root, text="Date (YYYY-MM-DD):").pack(pady=(10,0))
    entry_date = tk.Entry(root)
    entry_date.pack()

    # Campo: Description
    tk.Label(root, text="Description:").pack(pady=(10,0))
    entry_description = tk.Entry(root)
    entry_description.pack()

    # Botão de registrar
    tk.Button(root, text="Register Maintenance", command=on_register).pack(pady=15)

    # Área de exibição
    text_display = tk.Text(root, height=12, width=65)
    text_display.pack()

    update_display()
    root.mainloop()





