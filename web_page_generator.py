#Import the necessary modules
import tkinter as tk
from tkinter import *
import webbrowser
from html import escape
from pathlib import Path


#Create the main application window
class ParentWindow(Frame):
    def __init__(self, master):
        Frame.__init__(self, master)

        #Set the window title
        self.master.title("Web Page Generator")

        #Creates a label with instructions for the user
        self.lbl = Label(self.master, text="Enter custom text or click the Default HTML page button")
        self.lbl.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky=W)

        #Creates an entry field for custom text
        self.txt = Entry(self.master, width=75)
        self.txt.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        #Creates a button for the default HTML page
        self.btn =  Button(self.master, text="Default HTML Page", width=30, height=2, command=self.defaultHTML)
        self.btn.grid(row=2, column=0, padx=10, pady=10)

        #Creates a button for the custom HTML page
        self.btn2= Button(self.master, text="Submit Custom Text", width=30, height=2, command=self.customHTML)
        self.btn2.grid(row=2, column=1, padx=10, pady=10)

        
    #Generates a webpage with the default message
    def defaultHTML(self):
        htmlText = "Stay tuned for our amazing summer sale!"

        #Create and write content to the HTML file
        htmlFile = open("index.html", "w")
        htmlContent = "<html>\n<body>\n<h2>" + htmlText + "</h1>\n</body>\n</html>"
        htmlFile.write(htmlContent)
        htmlFile.close()

        #Open the HTML file in a new browser tab
        webbrowser.open_new_tab(Path("index.html").resolve().as_uri())


    #Generates a web page with custom user input
    def customHTML(self):

        #Retrieves the text entered by the user
        htmlText = escape(self.txt.get())

        #Create and write custom content to the HTML file
        htmlFile = open("index.html", "w", encoding="utf-8")
        htmlContent = "<html>\n<body>\n<h2>" + htmlText + "</h1>\n</body>\n</html>"
        htmlFile.write(htmlContent)
        htmlFile.close()

        #Open the custom HTML page in a new browser tab
        webbrowser.open_new_tab(Path("index.html").resolve().as_uri())

        
        
#Starts the application
if __name__ == "__main__":
    root = tk.Tk()
    App = ParentWindow(root)
    root.mainloop()
        
