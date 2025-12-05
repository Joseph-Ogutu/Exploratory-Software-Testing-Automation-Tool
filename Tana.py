# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os

# Your 6 killer bugs already pre-loaded
default_data = [
    ["TC_001", "Homepage load", "Verify homepage loads without critical JS errors", "Fresh incognito", "1. Open https://www.jumia.co.ke\n2. Open DevTools → Console", "No errors", "New Relic blocked by CORS + SRI mismatch", "Fail", "High", "Affects every visitor"],
    ["TC_002", "New Relic script", "New Relic Browser agent fails to load", "Any page", "Network tab → newrelic", "200 OK", "CORS + SRI error", "Fail", "High", "Analytics completely broken"],
    ["TC_003", "Subresource Integrity", "SRI hash mismatch", "Any page", "View page source + console", "Hash matches", "Computed ≠ expected → blocked", "Fail", "High", "Security working, deployment broken"],
    ["TC_004", "GA cookies", "Google Analytics cookies rejected", "Any page", "DevTools → Cookies", "Cookies set", "_ga, _gcl_au rejected", "Fail", "Medium", "Marketing data lost"],
    ["TC_005", "User impact", "Core flows work despite errors", "Any page", "Browse → cart → checkout", "All works", "Shopping unaffected", "Pass", "N/A", "Silent failure"],
    ["TC_006", "Reproducibility", "Errors 100% consistent", "Multiple refreshes", "Hard refresh 10×", "Should be rare", "100% every time", "Fail", "High", "Every single user affected"],
]

data = default_data.copy()

def add_test_case():
    row = [
        entry_id.get().strip() or f"TC_{len(data)+1:03d}",
        entry_scenario.get("1.0", tk.END).strip(),
        entry_description.get("1.0", tk.END).strip(),
        entry_precond.get("1.0", tk.END).strip(),
        entry_steps.get("1.0", tk.END).strip(),
        entry_expected.get("1.0", tk.END).strip(),
        entry_actual.get("1.0", tk.END).strip(),
        combo_status.get(),
        combo_severity.get(),
        entry_notes.get("1.0", tk.END).strip()
    ]
    if not all(row[:7]):
        messagebox.showwarning("Missing", "Please fill all fields up to Actual Result!")
        return
    data.append(row)
    update_table()
    clear_fields()
    messagebox.showinfo("Success", f"Added {row[0]}")

def clear_fields():
    entry_id.delete(0, tk.END)
    for w in [entry_scenario, entry_description, entry_precond, entry_steps, entry_expected, entry_actual, entry_notes]:
        w.delete("1.0", tk.END)
    combo_status.set("Pass")
    combo_severity.set("Low")

def update_table():
    for i in tree.get_children():
        tree.delete(i)
    for i, row in enumerate(data, 1):
        tree.insert("", "end", values=row, tags=("even" if i%2==0 else "odd"))

def export_csv():
    path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")],
        title="Export Test Cases"
    )
    if path:
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Test ID","Test Scenario","Test Case Description","Preconditions","Test Steps","Expected Result","Actual Result","Status","Severity","Notes / Evidence"])
            w.writerows(data)
        messagebox.showinfo("Exported!", f"Saved to:\n{path}")
        os.system(f'xdg-open "{os.path.dirname(path)}"')  # Opens folder on Linux

# === GUI ===
root = tk.Tk()
root.title("System Automation – Tana Fellowship Testing Tool")
root.geometry("1400x800")

tk.Label(root, text="Automation Exploratory Testing Software  – Joseph Ogutu", font=("Arial", 18, "bold")).pack(pady=10)

# Input area
frame = tk.Frame(root)
frame.pack(pady=10, fill="x", padx=20)

# 8 text fields (all Text widgets now for simplicity)
entry_id = tk.Entry(frame, width=20, font=("Arial", 10))
entry_id.grid(row=0, column=1, sticky="w", pady=4)
tk.Label(frame, text="Test ID (optional):", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", padx=5)

fields = ["Test Scenario", "Test Case Description", "Preconditions", "Test Steps", "Expected Result", "Actual Result", "Notes / Evidence"]
entries = []
for i, text in enumerate(fields, 1):
    tk.Label(frame, text=text + ":", font=("Arial", 10, "bold")).grid(row=i, column=0, sticky="nw", padx=5, pady=4)
    height = 4 if "Steps" in text or "Notes" in text else 2
    txt = tk.Text(frame, height=height, width=100, wrap="word")
    txt.grid(row=i, column=1, columnspan=3, pady=4, padx=5)
    entries.append(txt)

entry_scenario, entry_description, entry_precond, entry_steps, entry_expected, entry_actual, entry_notes = entries

# Status & Severity
tk.Label(frame, text="Status:", font=("Arial", 10, "bold")).grid(row=8, column=0, sticky="w", padx=5, pady=8)
combo_status = ttk.Combobox(frame, values=["Pass", "Fail"], state="readonly", width=12)
combo_status.set("Pass")
combo_status.grid(row=8, column=1, sticky="w", pady=8)

tk.Label(frame, text="Severity:", font=("Arial", 10, "bold")).grid(row=9, column=0, sticky="w", padx=5)
combo_severity = ttk.Combobox(frame, values=["Low", "Medium", "High", "N/A"], state="readonly", width=12)
combo_severity.set("Low")
combo_severity.grid(row=9, column=1, sticky="w")

# Buttons
tk.Button(frame, text="Add Test Case", bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=20, command=add_test_case).grid(row=10, column=1, pady=20)
tk.Button(frame, text="Export to Excel-Ready CSV", bg="#2196F3", fg="white", font=("Arial", 14, "bold"), width=30, command=export_csv).grid(row=10, column=2, pady=20, padx=20)

# Table
tree_frame = tk.Frame(root)
tree_frame.pack(fill="both", expand=True, padx=20, pady=10)

tree = ttk.Treeview(tree_frame, columns=(0,1,2,3,4,5,6,7,8,9), show="headings", height=18)
cols = ["Test ID","Scenario","Description","Precond","Steps","Expected","Actual","Status","Severity","Notes"]
for i, col in enumerate(cols):
    tree.heading(i, text=col)
    tree.column(i, width=130, anchor="w")
tree.pack(side="left", fill="both", expand=True)

scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
scroll.pack(side="right", fill="y")
tree.configure(yscrollcommand=scroll.set)

tree.tag_configure("odd", background="#f9f9f9")
tree.tag_configure("even", background="#ffffff")

update_table()
root.mainloop()