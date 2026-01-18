import tkinter as tk
from bacteria import Bacteria

class ConstVarWindow(tk.Toplevel):
    def __init__(self, master, bacteria: Bacteria):
        super().__init__(master)
        self.title("Constant Parameters")
        self.geometry("300x300")
        self.bacteria = bacteria
        self.widgets()
        self.widgets_layout()

    def widgets(self):
        self.lbl_No = tk.Label(self, text="Initial Population (No)")
        self.var_No = tk.StringVar(value=str(self.bacteria.specie.No))
        self.entry_No = tk.Entry(self, textvariable=self.var_No, justify='right', width=10)
        self.lbl_Kbase = tk.Label(self, text="Base Carrying Capacity (K_base)")
        self.var_Kbase = tk.StringVar(value=str(self.bacteria.specie.K_base))
        self.entry_Kbase = tk.Entry(self, textvariable=self.var_Kbase, justify='right', width=10)
        self.lbl_rbase = tk.Label(self, text="Base Growth Rate (r_base)")
        self.var_rbase = tk.StringVar(value=str(self.bacteria.specie.r_base))
        self.entry_rbase = tk.Entry(self, textvariable=self.var_rbase, justify='right', width=10)
        self.lbl_Topt = tk.Label(self, text="Optimal Temperature (T_opt)")
        self.var_Topt = tk.StringVar(value=str(self.bacteria.specie.T_opt))
        self.entry_Topt = tk.Entry(self, textvariable=self.var_Topt, justify='right', width=10)
        self.lbl_Tsigma = tk.Label(self, text="Temperature Std Dev (T_sigma)")
        self.var_Tsigma = tk.StringVar(value=str(self.bacteria.specie.T_sigma))
        self.entry_Tsigma = tk.Entry(self, textvariable=self.var_Tsigma, justify='right', width=10)
        self.lbl_Phopt = tk.Label(self, text="Optimal pH Level (pH_opt)")
        self.var_Phopt = tk.StringVar(value=str(self.bacteria.specie.pH_opt))
        self.entry_Phopt = tk.Entry(self, textvariable=self.var_Phopt, justify='right', width=10)
        self.lbl_Phsigma = tk.Label(self, text="pH Level Std Dev (pH_sigma)")
        self.var_Phsigma = tk.StringVar(value=str(self.bacteria.specie.pH_sigma))
        self.entry_Phsigma = tk.Entry(self, textvariable=self.var_Phsigma, justify='right', width=10)
        self.lbl_Lagbase = tk.Label(self, text="Base Lag Time (Lag_time_base)")
        self.var_Lagbase = tk.StringVar(value=str(self.bacteria.specie.Lag_time_base))
        self.entry_Lagbase = tk.Entry(self, textvariable=self.var_Lagbase, justify='right', width=10)
        self.btn_apply = tk.Button(self, text="Apply", command = lambda: self.update_parameters())

    def widgets_layout(self):
        self.lbl_No.grid(row=0, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_No.grid(row=0, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_Kbase.grid(row=1, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_Kbase.grid(row=1, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_rbase.grid(row=2, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_rbase.grid(row=2, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_Topt.grid(row=3, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_Topt.grid(row=3, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_Tsigma.grid(row=4, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_Tsigma.grid(row=4, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_Phopt.grid(row=5, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_Phopt.grid(row=5, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_Phsigma.grid(row=6, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_Phsigma.grid(row=6, column=1, padx=(0, 10), pady=(10,0))
        self.lbl_Lagbase.grid(row=7, column=0, sticky='w', padx=(10, 5), pady=(10,0))
        self.entry_Lagbase.grid(row=7, column=1, padx=(0, 10), pady=(10,0))
        self.btn_apply.grid(row=8, column=0, columnspan=2, pady=(10,0))

    def update_parameters(self):
        try: self.bacteria.specie.No = float(self.entry_No.get())
        except: pass
        try: self.bacteria.specie.K_base = float(self.entry_Kbase.get())
        except: pass
        try: self.bacteria.specie.r_base = float(self.entry_rbase.get())
        except: pass
        try: self.bacteria.specie.T_opt = float(self.entry_Topt.get())
        except: pass    
        try: self.bacteria.specie.T_sigma = float(self.entry_Tsigma.get())
        except: pass
        try: self.bacteria.specie.pH_opt = float(self.entry_Phopt.get())
        except: pass
        try: self.bacteria.specie.pH_sigma = float(self.entry_Phsigma.get())
        except: pass    
        try: self.bacteria.specie.Lag_time_base = float(self.entry_Lagbase.get())
        except: pass
        self.master.update_parameters()

    def reset_parameters(self):
        self.var_No.set(str(self.bacteria.specie.No))
        self.var_Kbase.set(str(self.bacteria.specie.K_base))
        self.var_rbase.set(str(self.bacteria.specie.r_base))
        self.var_Topt.set(str(self.bacteria.specie.T_opt))
        self.var_Tsigma.set(str(self.bacteria.specie.T_sigma))
        self.var_Phopt.set(str(self.bacteria.specie.pH_opt))
        self.var_Phsigma.set(str(self.bacteria.specie.pH_sigma))
        self.var_Lagbase.set(str(self.bacteria.specie.Lag_time_base))
