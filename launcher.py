import customtkinter as ctk
from main import main

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("1000x600")
app.title("PHANTOM BOXING")

title = ctk.CTkLabel(
    app,
    text="🥊 PHANTOM BOXING",
    font=("Arial", 32, "bold")
)
title.pack(pady=30)

def start_training():
    app.withdraw()
    main()
    app.deiconify()

start_btn = ctk.CTkButton(
    app,
    text="▶ Start Training",
    width=250,
    height=60,
    command=start_training
)
start_btn.pack(pady=15)

stats_btn = ctk.CTkButton(
    app,
    text="📊 Player History",
    width=250,
    height=60
)
stats_btn.pack(pady=15)

leader_btn = ctk.CTkButton(
    app,
    text="🏆 Leaderboard",
    width=250,
    height=60
)
leader_btn.pack(pady=15)

exit_btn = ctk.CTkButton(
    app,
    text="❌ Exit",
    width=250,
    height=60,
    fg_color="red",
    command=app.destroy
)
exit_btn.pack(pady=15)

app.mainloop()