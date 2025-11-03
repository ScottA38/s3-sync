import tkinter as tk
from tkinter import ttk
# import filedialog module
from tkinter import filedialog
import os

class App(tk.Tk):
    search_dir = os.environ.get('S3_CONFIG_SEARCH_DIR')

    def __init__(self):
        super().__init__()
        self.title("S3 Sync configurator")
        # Set window size
        self.geometry("1000x800")
        #Set window background color
        self.config(background = "white", border="10p", borderwidth="2p")
        self.columnconfigure(list(range(1,10)), weight=1)
        self.rowconfigure(list(range(1,10)), weight=1)
        self.directory_display = tk.Variable(value=[])
        self.directory_display_list = tk.Listbox(master=self, listvariable=self.directory_display, background="white",
                                                 foreground="black")
        # Create a File Explorer label
        self.label_file_explorer = ttk.Label(self, text = "Select directories to include in S3 Sync")
        self.button_explore = ttk.Button(self, text = "Browse Files", command = self.directory_selector)
        self.button_exit = ttk.Button(self, text = "Exit", command = exit)
        self.button_explore.grid(column = 4, row = 1)
        self.button_exit.grid(column = 6, row = 1)
        self.directory_display_list.grid(column=2, row=2, columnspan=5, rowspan=5)

    """
        Recursive function to select multiple directories sequentially (from SO https://stackoverflow.com/a/62998788/8814328)
    """
    def directory_selector(self):
        directory_path_string = filedialog.askdirectory(initialdir=self.search_dir, title="Select directory or Cancel to end")
        print(f'Adding ${directory_path_string} to list')
        self.directory_display_list.insert(tk.END, directory_path_string)

if __name__ == "__main__":
  app = App()
  app.mainloop()