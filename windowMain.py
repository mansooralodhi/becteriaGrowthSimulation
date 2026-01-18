import tkinter as tk
from tkinter import StringVar, filedialog
from dataclasses import asdict
from bacteria import Bacteria, Specie
from canvas import Canvas
from windowConstVar import ConstVarWindow

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Bacterial Growth Simulation")
        self.geometry("750x350")
        self.bacteria = Bacteria(Specie())
        self.constVarWindow = None
        self.parameters_file = 'parameters_export.txt'
        self.widgets()
        self.widgets_layout()
        self.widgets_resize()
        self.reset_parameters(self.bacteria)

    def widgets(self):
        self.frame = tk.LabelFrame(self, text="Control Parameters", padx=5, pady=5, relief=tk.GROOVE, borderwidth=4)
        self.graphframe = tk.Frame(self)
        self.lbl_bacteria = tk.Label(self.frame, text = 'Bacteria')
        self.var_bacteria_name = StringVar(value=self.bacteria.specie.name)
        self.entry_bacteria = tk.Entry(self.frame, textvariable=self.var_bacteria_name, justify='left', width=20)
        self.entry_bacteria.bind("<Return>", lambda _: self.update_parameters())
        self.lbl_t = tk.Label(self.frame, text="Temperature (°C) ")
        self.scale_t = tk.Scale(self.frame, from_=20, to=60, variable=self.bacteria.specie.T, orient='horizontal', length=200 , command = lambda _ : self.update_parameters())
        self.lbl_ph = tk.Label(self.frame, text="pH Level ")
        self.scale_ph = tk.Scale(self.frame, from_=3, to=9, resolution=.5, variable=self.bacteria.specie.pH, orient='horizontal', length=200, command = lambda _ : self.update_parameters())
        self.lbl_n = tk.Label(self.frame, text="Nutrient Level (0-1) ")
        self.scale_n = tk.Scale(self.frame, from_=0, to=1, resolution=0.1, variable=self.bacteria.specie.n, orient='horizontal', length=200, command = lambda _ : self.update_parameters())
        self.lbl_xrange = tk.Label(self.frame, text="Time Range (H)  ")
        self.var_xmin = StringVar(value=str(self.bacteria.specie.t_start))
        self.entry_xmin = tk.Entry(self.frame, textvariable=self.var_xmin, justify='right', width=10)
        self.entry_xmin.bind("<Return>", lambda _: self.update_parameters())
        self.var_xmax = StringVar(value=str(self.bacteria.specie.t_end))
        self.entry_xmax = tk.Entry(self.frame, textvariable=self.var_xmax, justify='right', width=10)
        self.entry_xmax.bind("<Return>", lambda _: self.update_parameters())
        self.btn_constvar = tk.Button(self.frame, text='Constant Parameters', command = lambda: self.constantvar_window())
        self.btn_export = tk.Button(self.frame, text='Export to CSV', command = lambda: self.select_directory())
        self.btn_resetpar = tk.Button(self.frame, text='Reset Parameters', command = lambda: self.reset_parameters())
        self.btn_quit = tk.Button(self.frame, text="Quit", command = lambda: exit())
        self.btn_import = tk.Button(self.frame, text='Import from CSV', command = lambda: self.select_file())

    def widgets_layout(self):
        self.frame.grid(row=0, column=0, sticky='nsew', padx=(10, 0), pady=(20, 0))
        self.lbl_bacteria.grid(row=0, column=0, sticky='w')
        self.entry_bacteria.grid(row=0, column=1, columnspan=2, sticky='ew')
        self.lbl_t.grid(row=1, column=0, sticky='w', pady=(10,0))
        self.scale_t.grid(row=1, column=1, columnspan=2, sticky='ew', pady=(10,0))
        self.lbl_ph.grid(row=2, column=0, sticky='w')
        self.scale_ph.grid(row=2, column=1, columnspan=2, sticky='ew')
        self.lbl_n.grid(row=3, column=0, sticky='w')
        self.scale_n.grid(row=3, column=1, columnspan=2, sticky='ew')
        self.lbl_xrange.grid(row=4, column=0, sticky='w')
        self.entry_xmin.grid(row=4, column=1, sticky='ew')
        self.entry_xmax.grid(row=4, column=2, sticky='ew')
        self.btn_constvar.grid(row=5, column=0, columnspan=3, sticky='ew', padx=(0,5), pady=(15,0))
        self.btn_resetpar.grid(row=6, column=0, sticky='ew', padx=(0,0), pady=(10,0))
        self.btn_export.grid(row=6, column=1, sticky='ew', padx=(0,5), pady=(10,0))
        self.btn_import.grid(row=6, column=2, sticky='ew', padx=(0,0), pady=(10,0))
        self.graphframe.grid(row=0, column=3, sticky='nsew', padx=(20,0), pady=(20, 0))
        
    def widgets_resize(self):
        pass
        # for i in range(self.frame.grid_size()[0]):
        #     self.frame.grid_columnconfigure(i, weight=1)
        # self.rowconfigure(0, weight=1)
        # self.columnconfigure(0, weight=1)
        # for i in range(3): 
        #     self.frame.columnconfigure(i, weight=1)
        # for i in range(6): 
        #     self.frame.rowconfigure(i, weight=1)
        # self.graphframe.rowconfigure(0, weight=1)
        # self.graphframe.columnconfigure(0, weight=1)

    def update_parameters(self):
        try: self.bacteria.specie.name = str(self.entry_bacteria.get())
        except: pass
        try: self.bacteria.specie.T = float(self.scale_t.get()) 
        except: pass
        try: self.bacteria.specie.pH = float(self.scale_ph.get())
        except: pass
        try: self.bacteria.specie.n = float(self.scale_n.get())
        except: pass
        try: self.bacteria.specie.t_start = int(self.entry_xmin.get())
        except: pass
        try: self.bacteria.specie.t_end = int(self.entry_xmax.get())
        except: pass
        try: self.bacteria.specie.t = np.arange(self.bacteria.specie.t_start, self.bacteria.specie.t_end, self.bacteria.specie.t_step) 
        except: pass
        Canvas(self.graphframe, self.bacteria)
    
    def reset_parameters(self, bacteria=None):
        if bacteria is None:
            bacteria = Bacteria(Specie())
        self.bacteria = bacteria
        self.var_bacteria_name.set(self.bacteria.specie.name)
        self.scale_t.set(self.bacteria.specie.T)
        self.scale_ph.set(self.bacteria.specie.pH)
        self.scale_n.set(self.bacteria.specie.n)
        self.var_xmin.set(str(self.bacteria.specie.t_start))
        self.var_xmax.set(str(self.bacteria.specie.t_end))
        if self.constVarWindow is not None and self.constVarWindow.winfo_exists(): 
            self.constVarWindow.bacteria = self.bacteria
            self.constVarWindow.reset_parameters()
        Canvas(self.graphframe, self.bacteria)

    def constantvar_window(self):
        if self.constVarWindow is None or not self.constVarWindow.winfo_exists():
            self.constVarWindow =  ConstVarWindow(self, self.bacteria)
        else:
            self.constVarWindow.lift()
            self.constVarWindow.focus_force()

    def export_parameters(self):
        parameters = asdict(self.bacteria.specie)
        with open(self.parameters_file, 'w') as f:
            for key, value in parameters.items():
                if key == 't': continue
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
        self.bacteria = Bacteria(Specie(**parameters))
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

