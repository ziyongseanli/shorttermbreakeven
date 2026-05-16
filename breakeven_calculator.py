import tkinter as tk
from tkinter import font as tkfont

BG = "#1e2433"
PANEL = "#252d3d"
ACCENT = "#4f8ef7"
TEXT = "#e8ecf4"
MUTED = "#8a93a8"
ERROR = "#f76f6f"
SUCCESS = "#4fcf8e"
ENTRY_BG = "#2e3850"
BORDER = "#3a4560"


def calculate():
    try:
        G = float(entry_G.get())
        P = float(entry_P.get())
        denominator = 0.459 * P - 0.078319 * G
        if denominator == 0:
            show_result(None, "Division by zero — check your inputs.")
            return
        D = (0.17 * P * G) / denominator
        show_result(D)
    except ValueError:
        show_result(None, "Please enter valid numbers.")


def show_result(value, error=None):
    if error:
        result_value.config(text="—", fg=ERROR)
        result_note.config(text=error, fg=ERROR)
    else:
        sign = "+" if value >= 0 else ""
        result_value.config(text=f"{sign}{value:,.4f}", fg=SUCCESS)
        result_note.config(
            text="Minimum Dip for Selling Today  (positive = must rise; negative = can drop this much)",
            fg=MUTED,
        )


def clear_result(*_):
    result_value.config(text="—", fg=MUTED)
    result_note.config(text="Fill in G and P, then click Calculate.", fg=MUTED)


root = tk.Tk()
root.title("Short-Term Break-Even Calculator")
root.configure(bg=BG)
root.resizable(False, False)

# ── fonts ──────────────────────────────────────────────────────────────────
title_font = tkfont.Font(family="Segoe UI", size=13, weight="bold")
label_font = tkfont.Font(family="Segoe UI", size=10, weight="bold")
annot_font = tkfont.Font(family="Segoe UI", size=8)
entry_font = tkfont.Font(family="Segoe UI", size=14)
result_font = tkfont.Font(family="Segoe UI", size=22, weight="bold")
btn_font   = tkfont.Font(family="Segoe UI", size=11, weight="bold")

PADX = 32
PADY = 6

# ── title ──────────────────────────────────────────────────────────────────
tk.Label(root, text="Short-Term Break-Even Calculator",
         font=title_font, bg=BG, fg=ACCENT).pack(pady=(24, 4))
tk.Label(root, text="D  =  (0.17 · P · G) / (0.459 · P  −  0.078319 · G)",
         font=annot_font, bg=BG, fg=MUTED).pack(pady=(0, 18))

# ── input panel ────────────────────────────────────────────────────────────
panel = tk.Frame(root, bg=PANEL, bd=0, relief="flat",
                 highlightbackground=BORDER, highlightthickness=1)
panel.pack(padx=PADX, pady=4, fill="x")

def make_input(parent, var_letter, annotation):
    row = tk.Frame(parent, bg=PANEL)
    row.pack(fill="x", padx=24, pady=12)

    header = tk.Frame(row, bg=PANEL)
    header.pack(fill="x")
    tk.Label(header, text=var_letter, font=label_font, bg=PANEL, fg=ACCENT,
             width=3, anchor="w").pack(side="left")
    tk.Label(header, text=annotation, font=annot_font, bg=PANEL, fg=MUTED,
             anchor="w").pack(side="left")

    var = tk.StringVar()
    entry = tk.Entry(row, textvariable=var, font=entry_font,
                     bg=ENTRY_BG, fg=TEXT, insertbackground=ACCENT,
                     relief="flat", bd=6, width=22)
    entry.pack(fill="x", pady=(4, 0))
    entry.bind("<KeyRelease>", clear_result)
    return entry

entry_G = make_input(panel, "G", "Embedded Gain Before Tax")

sep = tk.Frame(panel, bg=BORDER, height=1)
sep.pack(fill="x", padx=24)

entry_P = make_input(panel, "P", "Current Stock Value")

# ── button ──────────────────────────────────────────────────────────────────
btn = tk.Button(root, text="Calculate", font=btn_font,
                bg=ACCENT, fg="#ffffff", activebackground="#3a78e0",
                activeforeground="#ffffff", relief="flat", bd=0,
                padx=0, pady=10, cursor="hand2", command=calculate)
btn.pack(padx=PADX, pady=14, fill="x")
root.bind("<Return>", lambda e: calculate())

# ── result panel ────────────────────────────────────────────────────────────
res_panel = tk.Frame(root, bg=PANEL, bd=0, relief="flat",
                     highlightbackground=BORDER, highlightthickness=1)
res_panel.pack(padx=PADX, pady=4, fill="x")

tk.Label(res_panel, text="D", font=label_font, bg=PANEL, fg=ACCENT,
         anchor="w").pack(padx=24, pady=(14, 0), fill="x")

result_value = tk.Label(res_panel, text="—", font=result_font,
                        bg=PANEL, fg=MUTED, anchor="w")
result_value.pack(padx=24, pady=(2, 0), fill="x")

result_note = tk.Label(res_panel,
                       text="Fill in G and P, then click Calculate.",
                       font=annot_font, bg=PANEL, fg=MUTED,
                       anchor="w", wraplength=340, justify="left")
result_note.pack(padx=24, pady=(4, 16), fill="x")

# ── footer ──────────────────────────────────────────────────────────────────
tk.Label(root, text="Press Enter or click Calculate to compute.",
         font=annot_font, bg=BG, fg=MUTED).pack(pady=(8, 20))

root.mainloop()
