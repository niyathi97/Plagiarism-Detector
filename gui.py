import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
from main import plagiarism_percentage


def check_plagiarism():

    original = original_text.get("1.0", tk.END)
    submitted = submitted_text.get("1.0", tk.END)

    score, matches = plagiarism_percentage(
        original,
        submitted
    )

    progress["value"] = score

    score_label.config(
        text=f"Plagiarism Score: {score}%"
    )

    if score < 30:
        risk_label.config(
            text="LOW RISK",
            fg="green"
        )

    elif score < 70:
        risk_label.config(
            text="MEDIUM RISK",
            fg="orange"
        )

    else:
        risk_label.config(
            text="HIGH RISK",
            fg="red"
        )

    total_words = len(
        submitted.split()
    )

    matched_words = len(matches)

    stats_label.config(
        text=f"Total Words: {total_words}     Matched Words: {matched_words}"
    )

    result_box.delete(
        1.0,
        tk.END
    )

    result_box.insert(
        tk.END,
        "Matched Words\n\n"
    )

    for word in sorted(set(matches)):

        result_box.insert(
            tk.END,
            word + "\n"
        )


root = tk.Tk()

root.title(
    "Plagiarism Detector"
)

root.geometry("1100x750")

root.configure(
    bg="#EAF4FF"
)

# Title

title = tk.Label(
    root,
    text="📄 Plagiarism Detector Using String Matching",
    font=("Arial", 22, "bold"),
    bg="#EAF4FF",
    fg="#003366"
)

title.pack(
    pady=15
)

# Original Text

tk.Label(
    root,
    text="Original Document",
    font=("Arial", 12, "bold"),
    bg="#EAF4FF"
).pack()

original_text = ScrolledText(
    root,
    width=120,
    height=8
)

original_text.pack(
    pady=10
)

# Submitted Text

tk.Label(
    root,
    text="Submitted Document",
    font=("Arial", 12, "bold"),
    bg="#EAF4FF"
).pack()

submitted_text = ScrolledText(
    root,
    width=120,
    height=8
)

submitted_text.pack(
    pady=10
)

# Button

check_btn = tk.Button(
    root,
    text="Check Plagiarism",
    bg="#0066CC",
    fg="white",
    font=("Arial", 12, "bold"),
    width=25,
    command=check_plagiarism
)

check_btn.pack(
    pady=15
)

# Progress Bar

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=500,
    mode="determinate"
)

progress.pack(
    pady=10
)

# Score

score_label = tk.Label(
    root,
    text="Plagiarism Score: 0%",
    font=("Arial", 18, "bold"),
    bg="#EAF4FF"
)

score_label.pack()

# Risk

risk_label = tk.Label(
    root,
    text="LOW RISK",
    font=("Arial", 16, "bold"),
    bg="#EAF4FF",
    fg="green"
)

risk_label.pack()

# Statistics

stats_label = tk.Label(
    root,
    text="Total Words: 0     Matched Words: 0",
    font=("Arial", 12),
    bg="#EAF4FF"
)

stats_label.pack(
    pady=10
)

# Results

result_box = ScrolledText(
    root,
    width=80,
    height=12
)

result_box.pack(
    pady=15
)

footer = tk.Label(
    root,
    text="DSA Concepts: String Matching • Hash Set • Similarity Detection",
    font=("Arial", 10, "italic"),
    bg="#EAF4FF",
    fg="gray"
)

footer.pack(
    pady=10
)

root.mainloop()