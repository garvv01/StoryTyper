import tkinter as tk

def on_key(event):
    root.after_cancel(on_key.after_id)
    on_key.after_id = root.after(5000, on_timeout)

def on_timeout():
    print("User typed:", type_box.get())
    root.destroy()

root = tk.Tk()
root.title("Story Typer")
root.geometry("500x500")

type_box = tk.Entry(root, width=50)
type_box.pack(pady=20, padx=20, ipadx=10, ipady=10)
type_box.bind("<KeyRelease>", on_key)

on_key.after_id = root.after(5000, on_timeout)

root.mainloop()