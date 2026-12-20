
import tkinter as tk
from tkinter import ttk, messagebox

# Main Window
root = tk.Tk()
root.title("Student Utility Dashboard")
root.geometry("1050x850")
root.minsize(900, 750)
root.configure(bg="#eef2f7")

# Colors
NAVY = "#172554"
BLUE = "#2563eb"
WHITE = "#ffffff"
BG = "#eef2f7"

# ================= MENU =================

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Clear Form", command=lambda: clear_form())
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=lambda: open_about())

menu_bar.add_cascade(label="File", menu=file_menu)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# ================= HEADER =================

header = tk.Frame(root, bg=NAVY, pady=20)
header.pack(fill="x")

tk.Label(
    header,
    text="STUDENT UTILITY DASHBOARD",
    font=("Arial", 22, "bold"),
    bg=NAVY,
    fg=WHITE
).pack()

tk.Label(
    header,
    text="Tkinter Widgets Learning Application",
    font=("Arial", 11),
    bg=NAVY,
    fg="#bfdbfe"
).pack(pady=5)

# ================= MAIN FRAME =================

main_frame = tk.Frame(root, bg=BG, padx=20, pady=15)
main_frame.pack(fill="both", expand=True)

# ================= CALCULATOR =================

calculator = tk.LabelFrame(
    main_frame,
    text="Calculator",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=15,
    pady=12
)
calculator.pack(fill="x", pady=8)

number_frame = tk.Frame(calculator, bg=WHITE)
number_frame.pack(fill="x")

tk.Label(
    number_frame,
    text="Number 1",
    bg=WHITE
).grid(row=0, column=0, padx=10)

num1 = tk.Entry(number_frame, font=("Arial", 11))
num1.grid(row=1, column=0, padx=10, pady=5)

tk.Label(
    number_frame,
    text="Number 2",
    bg=WHITE
).grid(row=0, column=1, padx=10)

num2 = tk.Entry(number_frame, font=("Arial", 11))
num2.grid(row=1, column=1, padx=10, pady=5)

# Radiobuttons

operation = tk.StringVar(value="Addition")

tk.Label(
    number_frame,
    text="Select Operation",
    bg=WHITE
).grid(row=0, column=2, padx=10)

operation_frame = tk.Frame(number_frame, bg=WHITE)
operation_frame.grid(row=1, column=2, padx=10)

for op in ["Addition", "Subtraction", "Multiplication", "Division"]:
    tk.Radiobutton(
        operation_frame,
        text=op,
        variable=operation,
        value=op,
        bg=WHITE
    ).pack(anchor="w")

# Checkbutton

confirmation = tk.BooleanVar()

tk.Checkbutton(
    calculator,
    text="I confirm my calculation",
    variable=confirmation,
    bg=WHITE
).pack(anchor="w", pady=5)

# Result Label

result_label = tk.Label(
    calculator,
    text="Result will appear here",
    font=("Arial", 13, "bold"),
    bg="#dbeafe",
    fg=NAVY,
    pady=10
)
result_label.pack(fill="x", pady=8)

# Calculator Function

def calculate():
    try:
        a = float(num1.get())
        b = float(num2.get())

        if operation.get() == "Addition":
            answer = a + b

        elif operation.get() == "Subtraction":
            answer = a - b

        elif operation.get() == "Multiplication":
            answer = a * b

        elif operation.get() == "Division":
            if b == 0:
                raise ZeroDivisionError
            answer = a / b

        if not confirmation.get():
            messagebox.showwarning(
                "Confirmation",
                "Please confirm your calculation first."
            )
            return

        result_label.config(
            text=f"Result = {answer:g}"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers."
        )

    except ZeroDivisionError:
        messagebox.showerror(
            "Math Error",
            "Cannot divide by zero."
        )

# Calculator Buttons

button_frame = tk.Frame(calculator, bg=WHITE)
button_frame.pack()

tk.Button(
    button_frame,
    text="CALCULATE",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=15,
    command=calculate
).pack(side="left", padx=5)

# ================= STUDENT INFORMATION =================

details_frame = tk.Frame(main_frame, bg=BG)
details_frame.pack(fill="both", expand=True, pady=8)

# Left Section

left_frame = tk.LabelFrame(
    details_frame,
    text="Student Preferences",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    padx=12,
    pady=10
)
left_frame.pack(side="left", fill="both", expand=True, padx=5)

# Combobox

tk.Label(
    left_frame,
    text="Select Course:",
    bg=WHITE
).pack(anchor="w")

course = ttk.Combobox(
    left_frame,
    values=[
        "Python Programming",
        "Artificial Intelligence",
        "Cyber Security",
        "Web Development"
    ],
    state="readonly"
)
course.pack(fill="x", pady=5)
course.set("Select Course")

# Spinbox

tk.Label(
    left_frame,
    text="Study Hours:",
    bg=WHITE
).pack(anchor="w", pady=(8, 0))

hours = tk.Spinbox(
    left_frame,
    from_=1,
    to=12,
    width=10
)
hours.pack(anchor="w", pady=5)

# Scale

tk.Label(
    left_frame,
    text="Daily Progress:",
    bg=WHITE
).pack(anchor="w", pady=(8, 0))

progress = tk.IntVar(value=50)

tk.Scale(
    left_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=progress,
    bg=WHITE,
    length=250
).pack(fill="x")

# Listbox

tk.Label(
    left_frame,
    text="Select Subject:",
    bg=WHITE
).pack(anchor="w", pady=(8, 0))

subject_frame = tk.Frame(left_frame, bg=WHITE)
subject_frame.pack(fill="x", pady=5)

subjects = tk.Listbox(
    subject_frame,
    height=4,
    exportselection=False
)
subjects.pack(side="left", fill="x", expand=True)

for subject in [
    "Programming",
    "Database Systems",
    "Networking",
    "Artificial Intelligence",
    "Information Security"
]:
    subjects.insert(tk.END, subject)

subject_scroll = tk.Scrollbar(
    subject_frame,
    command=subjects.yview
)
subject_scroll.pack(side="right", fill="y")

subjects.config(yscrollcommand=subject_scroll.set)

# Right Section

right_frame = tk.LabelFrame(
    details_frame,
    text="Additional Information",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    padx=12,
    pady=10
)
right_frame.pack(side="right", fill="both", expand=True, padx=5)

# Text Widget

tk.Label(
    right_frame,
    text="Additional Comments:",
    bg=WHITE
).pack(anchor="w")

text_frame = tk.Frame(right_frame, bg=WHITE)
text_frame.pack(fill="both", expand=True, pady=5)

comments = tk.Text(
    text_frame,
    height=7,
    width=35,
    font=("Arial", 10),
    wrap="word"
)
comments.pack(side="left", fill="both", expand=True)

comment_scroll = tk.Scrollbar(
    text_frame,
    command=comments.yview
)
comment_scroll.pack(side="right", fill="y")

comments.config(yscrollcommand=comment_scroll.set)

# Student Status

status = tk.StringVar(value="Regular Student")

tk.Label(
    right_frame,
    text="Student Status:",
    bg=WHITE
).pack(anchor="w", pady=(8, 0))

tk.Radiobutton(
    right_frame,
    text="Regular Student",
    variable=status,
    value="Regular Student",
    bg=WHITE
).pack(anchor="w")

tk.Radiobutton(
    right_frame,
    text="Part-Time Student",
    variable=status,
    value="Part-Time Student",
    bg=WHITE
).pack(anchor="w")

# ================= CLEAR FUNCTION =================

def clear_form():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)

    operation.set("Addition")
    confirmation.set(False)

    result_label.config(
        text="Result will appear here"
    )

    course.set("Select Course")
    hours.delete(0, tk.END)
    hours.insert(0, "1")

    progress.set(50)
    subjects.selection_clear(0, tk.END)
    comments.delete("1.0", tk.END)

    status.set("Regular Student")

# ================= SUBMIT FUNCTION =================

def submit_details():

    if not course.get() or course.get() == "Select Course":
        messagebox.showwarning(
            "Missing Information",
            "Please select a course."
        )
        return

    selected = subjects.curselection()

    subject = (
        subjects.get(selected[0])
        if selected else "Not selected"
    )

    information = (
        f"Course: {course.get()}\n"
        f"Subject: {subject}\n"
        f"Study Hours: {hours.get()}\n"
        f"Daily Progress: {progress.get()}%\n"
        f"Student Status: {status.get()}\n\n"
        f"Comments:\n{comments.get('1.0', tk.END).strip() or 'None'}"
    )

    messagebox.showinfo(
        "Student Details",
        information
    )

# ================= ABOUT WINDOW =================

def open_about():

    about_window = tk.Toplevel(root)

    about_window.title("About Application")
    about_window.geometry("400x280")
    about_window.configure(bg=WHITE)
    about_window.resizable(False, False)

    tk.Label(
        about_window,
        text="STUDENT UTILITY DASHBOARD",
        font=("Arial", 15, "bold"),
        bg=WHITE,
        fg=NAVY
    ).pack(pady=25)

    tk.Label(
        about_window,
        text="Developed using Python Tkinter",
        font=("Arial", 11),
        bg=WHITE
    ).pack(pady=5)

    tk.Label(
        about_window,
        text="This application demonstrates\n"
             "different Tkinter widgets and their uses.",
        font=("Arial", 10),
        bg=WHITE,
        justify="center"
    ).pack(pady=15)

    tk.Button(
        about_window,
        text="CLOSE",
        bg=BLUE,
        fg=WHITE,
        width=12,
        command=about_window.destroy
    ).pack(pady=10)

# ================= FOOTER BUTTONS =================

footer = tk.Frame(main_frame, bg=BG, pady=12)
footer.pack(fill="x")

tk.Button(
    footer,
    text="SUBMIT DETAILS",
    bg="#15803d",
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=16,
    command=submit_details
).pack(side="left", padx=5)

tk.Button(
    footer,
    text="CLEAR FORM",
    bg="#d97706",
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=16,
    command=clear_form
).pack(side="left", padx=5)

tk.Button(
    footer,
    text="ABOUT APPLICATION",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=20,
    command=open_about
).pack(side="left", padx=5)

tk.Button(
    footer,
    text="EXIT",
    bg="#dc2626",
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=12,
    command=root.destroy
).pack(side="right", padx=5)

# Footer Note

tk.Label(
    root,
    text="Python Tkinter Widgets Assignment | Student Dashboard",
    bg=NAVY,
    fg=WHITE,
    font=("Arial", 9),
    pady=7
).pack(fill="x")

# Run Application
root.mainloop()
