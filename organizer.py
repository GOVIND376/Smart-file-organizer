from mover import organize_folder,undo_last_move

if __name__=="_main_":
    print("Smart Flie Organizer")
    print(" Organize Folder")
    print("Undo Last Move")
    choice = input("Ebter you choice : ")
    if choice == "1":
        folder = input("Enter folder path to organize : ").strip()
        organize_folder(folder)
    elif choice =="2":
        undo_last_move()
    else:
        print("Invalid choice.")    
    


 