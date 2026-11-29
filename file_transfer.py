import tkinter as tk
from tkinter import *
import tkinter.filedialog
import os
import shutil
from datetime import datetime, timedelta

class ParentWindow(Frame):
    def __init__(self, master):
        Frame.__init__(self, master)
        #Sets title of GUI window
        self.master.title("File Transfer")

        #Creates button to select files from source directory
        self.sourceDir_btn = Button(text="Select Source", width=20, command=self.sourceDir)
        #Positions source button in GUI using tkinter grid()
        self.sourceDir_btn.grid(row=0, column=0, padx=(20, 10), pady=(30, 0))

        #Creates entry for source directory selection
        self.source_dir = Entry(width=75)
        #Positions entry in GUI using tkinter grid() padx and pady are the same as
        #the button to ensure they will line up
        self.source_dir.grid(row=0, column=1, columnspan=2, padx=(20, 10), pady=(30, 0))

        #Creates button to select destination of files from destination directory
        self.destDir_btn = Button(text="Select Destination", width=20, command=self.destDir)
        #Positions destination button in GUI using tkinter grid()
        #on the next row under the source button
        self.destDir_btn.grid(row=1, column=0, padx=(20, 10), pady=(15, 10))

        #Creates entry for destination directory selection
        self.destination_dir = Entry(width=75)
        #Positions entry in GUI using tkinter grid() padx and pady are the same as
        #the button to ensure they will line up
        self.destination_dir.grid(row=1, column=1, columnspan=2, padx=(20, 10), pady=(15, 10))

        #Creates button to tranfer_files
        self.tranfer_btn = Button(text="Tranfer Files", width=20, command=self.tranferFiles)
        #Positions tranfer files button
        self.tranfer_btn.grid(row=2, column=1, padx=(200, 0), pady=(0, 15))

        #Creates an Exit button
        self.exit_btn = Button(text="Exit", width=20, command=self.exit_program)
        #Positions the Exit button
        self.exit_btn.grid(row=2, column=2, padx=(10, 40), pady=(0, 15))

    #Creates function to select source directory.
    def sourceDir(self):
        selectSourceDir = tkinter.filedialog.askdirectory()
        #The .delete(0, END) will clear the content that is inserted in the Entry widget,
        #this allows the path to be inserted into Entry widget properly.
        self.source_dir.delete(0, END)
        #The .insert method will insert the user selection to the source_dir Entry
        self.source_dir.insert(0, selectSourceDir)


    #Creates function to select destination directory.
    def destDir(self):
        selectDestDir = tkinter.filedialog.askdirectory()
        #The .delete(0, END) will clear the content that is inserted in the Entry widget,
        #this allows the path to be inserted into Entry widget properly.
        self.destination_dir.delete(0, END)
        #The .insert method will insert the user selection to the destination_dir Entry widget
        self.destination_dir.insert(0, selectDestDir)
            

    #Creates function to tranfer files modified within the last 24 hours
    def tranferFiles(self):
        #Gets source directory
        source = self.source_dir.get()

        #Gets destination directory
        destination = self.destination_dir.get()

        #Gets a list of files in the source directory
        source_files = os.listdir(source)

        #Gets the current date and time
        current_time = datetime.now()

        #Calculates the date and time 24 hours ago
        time_limit = current_time - timedelta(hours=24)

        #Runs through each file in the source directory
        for i in source_files:

            #Gets the complete path of each file
            file_path = os.path.join(source, i)

            #Makes sure the item is a file
            if os.path.isfile(file_path):
                
                #Gets the file's last modified timestamp
                modified_time = datetime.fromtimestamp(
                    os.path.getmtime(file_path)
                )

                #Checks if the file was modified within the last 24 hours
                if time_limit <= modified_time <= current_time:

                    #Moves the recent file to the destination directory
                    shutil.move(file_path, destination)

                    #Prints confirmation in the Python Shell
                    print(i + " was successfully tranferred.")

                else:
                    #Leaves older files in the source directory
                    print(i + " is older than 24 hours.")

    #Creates function to exit program
    def exit_program(self):
        #root is the main GUI window, the Tkinter destroy method
        #tells python to terminate root.mainloop and all widgets inside the GUI window
        root.destroy()














if __name__ == "__main__":
    root = tk.Tk()
    App = ParentWindow(root)
    root.mainloop()
        
