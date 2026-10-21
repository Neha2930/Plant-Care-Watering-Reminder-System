
import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ---------- Data Storage ----------
plants = []
growth_data = {}

# ---------- Main Application ----------
class PlantApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🌿 Plant Care & Watering Reminder System 🌿")
        self.geometry("850x650")
        self.configure(bg="#e8f6ef")

        # Container for all pages
        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (DashboardPage, AddPlantPage, ReminderPage, GrowthPage):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(DashboardPage)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()

# ---------- Dashboard ----------

class DashboardPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#e8f6ef")

        tk.Label(self, text="🌿 Plant Care Dashboard 🌿", font=("Arial", 22, "bold"), bg="#1abc9c", fg="white", pady=10).pack(fill="x")

        tk.Button(self, text="➕ Add Plant", font=("Arial", 12, "bold"), bg="#27ae60", fg="white",
                  command=lambda: controller.show_frame(AddPlantPage)).pack(pady=10)
        tk.Button(self, text="🔔 View Reminders", font=("Arial", 12, "bold"), bg="#f39c12", fg="white",
                  command=lambda: controller.show_frame(ReminderPage)).pack(pady=10)
        tk.Button(self, text="📈 Growth Tracker", font=("Arial", 12, "bold"), bg="#2980b9", fg="white",
                  command=lambda: controller.show_frame(GrowthPage)).pack(pady=10)

        # Table to show plant list
        tk.Label(self, text="🌱 Your Plants", font=("Arial", 14, "bold"), bg="#e8f6ef").pack(pady=10)
        self.tree = ttk.Treeview(self, columns=("Name", "Type", "WaterFreq", "LastWatered"), show="headings", height=10)
        self.tree.heading("Name", text="Plant Name")
        self.tree.heading("Type", text="Type")
        self.tree.heading("WaterFreq", text="Watering Every (days)")
        self.tree.heading("LastWatered", text="Last Watered")
        self.tree.pack(padx=30, pady=10, fill="x")

        self.update_table()

        tk.Button(self, text="🔄 Refresh List", font=("Arial", 11), bg="#16a085", fg="white",
                  command=self.update_table).pack(pady=10)

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for plant in plants:
            self.tree.insert("", "end", values=(
                plant["name"], plant["type"], plant["water_freq"], plant["last_watered"]
            ))

# ---------- Add Plant Page ----------
class AddPlantPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#fef9e7")

        tk.Label(self, text="➕ Add New Plant", font=("Arial", 22, "bold"), bg="#f1c40f", fg="white", pady=10).pack(fill="x")

        form = tk.Frame(self, bg="#fef9e7")
        form.pack(pady=20)

        tk.Label(form, text="Plant Name:", font=("Arial", 12, "bold"), bg="#fef9e7").grid(row=0, column=0, pady=8, sticky="e")
        tk.Label(form, text="Plant Type:", font=("Arial", 12, "bold"), bg="#fef9e7").grid(row=1, column=0, pady=8, sticky="e")
        tk.Label(form, text="Watering Frequency (days):", font=("Arial", 12, "bold"), bg="#fef9e7").grid(row=2, column=0, pady=8, sticky="e")
        tk.Label(form, text="Last Watered Date (YYYY-MM-DD):", font=("Arial", 12, "bold"), bg="#fef9e7").grid(row=3, column=0, pady=8, sticky="e")

        self.name_entry = tk.Entry(form, font=("Arial", 12))
        self.type_entry = tk.Entry(form, font=("Arial", 12))
        self.freq_entry = tk.Entry(form, font=("Arial", 12))
        self.date_entry = tk.Entry(form, font=("Arial", 12))

        self.name_entry.grid(row=0, column=1, padx=10)
        self.type_entry.grid(row=1, column=1, padx=10)
        self.freq_entry.grid(row=2, column=1, padx=10)
        self.date_entry.grid(row=3, column=1, padx=10)

        tk.Button(self, text="💾 Save Plant", font=("Arial", 12, "bold"), bg="#27ae60", fg="white",
                  command=self.save_plant).pack(pady=20)
        tk.Button(self, text="⬅ Back to Dashboard", font=("Arial", 11), bg="#7f8c8d", fg="white",
                  command=lambda: controller.show_frame(DashboardPage)).pack()

    def save_plant(self):
        name = self.name_entry.get().strip()
        ptype = self.type_entry.get().strip()
        try:
            freq = int(self.freq_entry.get().strip())
        except:
            messagebox.showerror("Error", "Watering frequency must be a number")
            return
        date = self.date_entry.get().strip()

        if not name or not ptype or not date:
            messagebox.showerror("Error", "All fields are required!")
            return

        plant = {
            "name": name,
            "type": ptype,
            "water_freq": freq,
            "last_watered": date
        }
        plants.append(plant)
        growth_data[name] = []
        messagebox.showinfo("Success", f"{name} added successfully!")

        self.name_entry.delete(0, "end")
        self.type_entry.delete(0, "end")
        self.freq_entry.delete(0, "end")
        self.date_entry.delete(0, "end")

# ---------- Reminder Page ----------
class ReminderPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f9ebea")

        tk.Label(self, text="🔔 Watering Reminders", font=("Arial", 22, "bold"), bg="#c0392b", fg="white", pady=10).pack(fill="x")
        tk.Button(self, text="⬅ Back", font=("Arial", 11), bg="#7f8c8d", fg="white",
                  command=lambda: controller.show_frame(DashboardPage)).pack(pady=10)

        self.text_box = tk.Text(self, height=20, width=80, font=("Arial", 12))
        self.text_box.pack(pady=10)
        tk.Button(self, text="🔄 Check Reminders", bg="#e74c3c", fg="white", font=("Arial", 12, "bold"),
                  command=self.check_reminders).pack(pady=10)

    def check_reminders(self):
        self.text_box.delete(1.0, "end")
        today = datetime.date.today()
        if not plants:
            self.text_box.insert("end", "No plants added yet.\n")
            return
        for plant in plants:
            last_date = datetime.datetime.strptime(plant["last_watered"], "%Y-%m-%d").date()
            days_since = (today - last_date).days
            if days_since >= plant["water_freq"]:
                self.text_box.insert("end", f"💧 {plant['name']} needs watering today!\n", "alert")
            else:
                remaining = plant["water_freq"] - days_since
                self.text_box.insert("end", f"✅ {plant['name']} needs watering in {remaining} days.\n")
        self.text_box.tag_config("alert", foreground="red", font=("Arial", 12, "bold"))

# ---------- Growth Tracker Page ----------
class GrowthPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#ebf5fb")

        tk.Label(self, text="📈 Growth Tracker", font=("Arial", 22, "bold"), bg="#3498db", fg="white", pady=10).pack(fill="x")
        tk.Button(self, text="⬅ Back", font=("Arial", 11), bg="#7f8c8d", fg="white",
                  command=lambda: controller.show_frame(DashboardPage)).pack(pady=10)

        form = tk.Frame(self, bg="#ebf5fb")
        form.pack(pady=10)
        tk.Label(form, text="Plant Name:", font=("Arial", 12, "bold"), bg="#ebf5fb").grid(row=0, column=0, padx=10)
        tk.Label(form, text="Height (cm):", font=("Arial", 12, "bold"), bg="#ebf5fb").grid(row=1, column=0, padx=10)
        tk.Label(form, text="Date (YYYY-MM-DD):", font=("Arial", 12, "bold"), bg="#ebf5fb").grid(row=2, column=0, padx=10)

        self.name_entry = tk.Entry(form, font=("Arial", 12))
        self.height_entry = tk.Entry(form, font=("Arial", 12))
        self.date_entry = tk.Entry(form, font=("Arial", 12))
        self.name_entry.grid(row=0, column=1)
        self.height_entry.grid(row=1, column=1)
        self.date_entry.grid(row=2, column=1)

        tk.Button(self, text="📊 Add Record", font=("Arial", 12, "bold"), bg="#2980b9", fg="white",
                  command=self.add_growth).pack(pady=10)
        tk.Button(self, text="📈 Show Growth Graph", font=("Arial", 12, "bold"), bg="#1f618d", fg="white",
                  command=self.plot_growth).pack(pady=10)

        self.fig = plt.Figure(figsize=(6, 4), facecolor="#ebf5fb")
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(pady=10)

    def add_growth(self):
        name = self.name_entry.get().strip()
        try:
            height = float(self.height_entry.get().strip())
        except:
            messagebox.showerror("Error", "Height must be a number")
            return
        date = self.date_entry.get().strip()

        if name not in growth_data:
            growth_data[name] = []
        growth_data[name].append((date, height))
        messagebox.showinfo("Success", f"Growth record added for {name}!")

        self.name_entry.delete(0, "end")
        self.height_entry.delete(0, "end")
        self.date_entry.delete(0, "end")

    def plot_growth(self):
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        for name, records in growth_data.items():
            if records:
                dates, heights = zip(*records)
                ax.plot(dates, heights, marker='o', label=name)
        ax.set_title("Plant Growth Over Time", fontsize=14)
        ax.set_xlabel("Date")
        ax.set_ylabel("Height (cm)")
        ax.legend()
        self.canvas.draw()

# ---------- Run App ----------
if __name__ == "__main__":
    app = PlantApp()
    app.mainloop()
