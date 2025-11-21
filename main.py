
import numpy as np
import tkinter as tk
from tkinter import StringVar, filedialog
from ecoli import Ecoli
from canvas import Canvas

class Application(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("E.coli Bacterial Growth Simulation")
        self.geometry("750x350")
        self.bacteria = Ecoli()
        self.parameters_file = 'appSimulation/parameters_export.txt'
        self.widgets()
        self.widgets_layout()
        self.reset_parameters(self.bacteria)

    def widgets(self):
        self.frame = tk.Frame(self)
        self.graphframe = tk.Frame(self)

        self.lbl_bacteria = tk.Label(self.frame, text=f"Bacteria  {self.bacteria.name}", font=("Arial", 10, "bold"))
        
        self.lbl_t = tk.Label(self.frame, text="Temperature (°C) ")
        self.scale_t = tk.Scale(self.frame, from_=20, to=60, variable=self.bacteria.T, orient='horizontal', length=200 , command = lambda _ : self.update_parameters())

        self.lbl_ph = tk.Label(self.frame, text="pH Level ")
        self.scale_ph = tk.Scale(self.frame, from_=3, to=9, resolution=.5, variable=self.bacteria.pH, orient='horizontal', length=200, command = lambda _ : self.update_parameters())

        self.lbl_n = tk.Label(self.frame, text="Nutrient Level (0-1) ")
        self.scale_n = tk.Scale(self.frame, from_=0, to=1, resolution=0.1, variable=self.bacteria.n, orient='horizontal', length=200, command = lambda _ : self.update_parameters())

        self.lbl_xrange = tk.Label(self.frame, text="Time Range (H)  ")
        self.entry_xmin = tk.Entry(self.frame, textvariable=StringVar(value="0"), justify='right', width=10)
        self.entry_xmin.bind("<Return>", lambda _: self.update_parameters())
        self.entry_xmax = tk.Entry(self.frame, textvariable=StringVar(value="40"), justify='right', width=10)
        self.entry_xmax.bind("<Return>", lambda _: self.update_parameters())
        
        self.btn_constvar = tk.Button(self.frame, text='Constant Parameters', command = lambda: self.constantvar_window())
        self.btn_export = tk.Button(self.frame, text='Export Parameters', command = lambda: self.select_directory())
        self.btn_resetpar = tk.Button(self.frame, text='Reset Parameters', command = lambda: self.reset_parameters())
        self.btn_quit = tk.Button(self.frame, text="Quit", command = lambda: exit())
        self.btn_import = tk.Button(self.frame, text='Import Parameters', command = lambda: self.select_file())

    def widgets_layout(self):
        self.frame.grid(row=0, column=0, sticky='nsew', pady=(20, 0))

        self.lbl_bacteria.grid(row=0, column=0, columnspan=3, sticky='ew')

        self.lbl_t.grid(row=1, column=0, sticky='w', pady=(10,0))
        self.scale_t.grid(row=1, column=1, columnspan=2, sticky='ew', pady=(10,0))

        self.lbl_ph.grid(row=2, column=0, sticky='w')
        self.scale_ph.grid(row=2, column=1, columnspan=2, sticky='ew')

        self.lbl_n.grid(row=3, column=0, sticky='w')
        self.scale_n.grid(row=3, column=1, columnspan=2, sticky='ew')

        self.lbl_xrange.grid(row=4, column=0, sticky='w')
        self.entry_xmin.grid(row=4, column=1, sticky='ew')
        self.entry_xmax.grid(row=4, column=2, sticky='ew')

        self.btn_constvar.grid(row=5, column=0, sticky='w', padx=(10,0), pady=(10,0))
        self.btn_export.grid(row=5, column=1, columnspan=2, sticky='w', pady=(10,0))
        self.btn_resetpar.grid(row=5, column=2, columnspan=2, sticky='w', padx=(5, 0), pady=(10,0))
        self.btn_import.grid(row=6, column=0, sticky='w', padx=(10,0), pady=(2,0))
        # self.btn_quit.grid(row=5, column=2, sticky='e',  pady=(10,0))

        self.graphframe.grid(row=0, column=3, sticky='nsew', padx=(20,0))
        
    def widgets_resize(self):
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        for i in range(3): 
            self.frame.columnconfigure(i, weight=1)
        for i in range(6): 
            self.frame.rowconfigure(i, weight=1)
        self.graphframe.rowconfigure(0, weight=1)
        self.graphframe.columnconfigure(0, weight=1)

    def update_parameters(self):
        try: self.bacteria.T = float(self.scale_t.get()) 
        except: pass
        try: self.bacteria.pH = float(self.scale_ph.get())
        except: pass
        try: self.bacteria.n = float(self.scale_n.get())
        except: pass
        try: self.bacteria.t_start = int(self.entry_xmin.get())
        except: pass
        try: self.bacteria.t_end = int(self.entry_xmax.get())
        except: pass
        try: self.bacteria.t = np.arange(self.bacteria.t_start, self.bacteria.t_end, self.bacteria.t_step) 
        except: pass
        Canvas(self.graphframe, self.bacteria)
    
    def reset_parameters(self, bacteria=None):
        if bacteria is None:
            bacteria = Ecoli()
        self.bacteria = bacteria
        self.scale_t.set(self.bacteria.T)
        self.scale_ph.set(self.bacteria.pH)
        self.scale_n.set(self.bacteria.n)
        self.entry_xmin.delete(0, tk.END)
        self.entry_xmin.insert(0, self.bacteria.t_start)
        self.entry_xmax.delete(0, tk.END)
        self.entry_xmax.insert(0, self.bacteria.t_end)
        Canvas(self.graphframe, self.bacteria)

    def constantvar_window(self):
        const_window = tk.Toplevel(self)
        const_window.geometry("300x300")
        const_window.title("Constant Parameters")
        a = Ecoli.__dict__
        for key, value in a.items():
            if  not key.startswith('__') and not callable(value):
                lbl = tk.Label(const_window, text=f"{key}: {value}")
                lbl.pack(anchor='w', padx=30, pady=2)
        const_window.grab_set()
    
    def export_parameters(self):
        parameters = Ecoli.obj2Dict(self.bacteria)
        with open(self.parameters_file, 'w') as f:
            for key, value in parameters.items():
                f.write(f"{key}: {value}\n")

    def import_parameters(self):
        parameters = dict()
        with open(self.parameters_file, 'r') as f:
            for line in f:
                key, value = line.strip().split(': ')
                try:
                    value = float(value)
                except: pass
                parameters[key] = value 
        self.bacteria = Ecoli.dict2Obj(parameters)
        self.bacteria.t = np.arange(self.bacteria.t_start, self.bacteria.t_end, self.bacteria.t_step)
        self.reset_parameters(self.bacteria)

    def select_file(self):
        file_path = filedialog.askopenfilename(title="Select Parameters File", filetypes=(("Text Files", "*.txt"), ("All Files", "*.*")))
        if file_path:
            self.parameters_file = file_path
            self.import_parameters()

    def select_directory(self):
        directory = filedialog.askdirectory(title="Select Folder to Save File")
        if directory:
            self.parameters_file = directory + '/parameters_export.txt'
            self.export_parameters()

if __name__ == '__main__':
    Application().mainloop()