import tkinter as tk
from tkinter import messagebox
root=tk.Tk()
root.title("TO DO LIST gui")
task_entry=tk.Entry(root,width=30)
task_entry.pack(pady=10)
task_listbox =tk.Listbox(root,width=40,height=15)
task_listbox.pack(pady=10)




def add_task():
    task=task_entry.get()
    if task_
    
    task_listbox.insert(tk.END,task)

add_button=tk.Button(root,text="Add task",command=add_task)
add_button.pack()

root.mainloop()