import tkinter as tk
from tkinter import filedialog, messagebox
from mover import organize_folder,undo_last_move


def select_folder():
    folder_path = filedialog.askdirectory()
    if folder_path:
        organize_folder(folder_path)
        messagebox.showinfo("Success","Files organized successfully !")
    
    
    
def undo_action():
    undo_last_move()
    messagebox.showinfo("Undo","Last move undone successfully!")
    
 
root = tk.Tk()
root.title("Smart File Organizer")
root.geometry("300x180")

tk.Label(root,text= "Smart File Organizer",font=("Arial",14,"bold")).pack(pady=10)
tk.Button(root,text= "Organize Folder",command= select_folder,width= 20).pack(pady= 5)
tk.Button(root,text= "Undo Last Move",command = undo_action,width=20).pack(pady= 5)
tk.Button(root,text= "Exit",command= root.quit,width=20).pack(pady=10)

root.mainloop()