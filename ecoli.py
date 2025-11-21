
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageTk

class Ecoli:
    name = "E.coli"
    No = .05
    K_base = 2.0
    r_base = .9
    T_opt = 37.0
    T_sigma = 4.0
    pH_opt = 7.0
    pH_sigma = 0.8
    Lag_time_base = .5


    def __init__(self, T = 37.0, pH = 7.0, n = 1.0, t_start=0, t_end=40, t_step=0.5) -> list:
        self.T = T
        self.pH = pH
        self.n = n
        self.t_start = t_start
        self.t_end = t_end
        self.t_step = t_step
        self.t = np.arange(t_start, t_end, t_step)

    def f_T(self):
        return np.exp( -0.5 * ((self.T - self.T_opt) / self.T_sigma) ** 2)
    
    def f_pH(self):
        return np.exp( -0.5 * ((self.pH - self.pH_opt) / self.pH_sigma) ** 2)
    
    def f_nut(self):
        return self.n
    
    def r_eff(self):
        return self.r_base * self.f_T() * self.f_pH() * self.f_nut()
    
    def K_eff(self):
        return self.K_base * (.5 + .5 * self.f_nut())
    
    def lag_time_sigma(self):
        return 1.5 * (1 - self.n) + 0.05 * abs(self.T-self.T_opt) + 0.2 * abs(self.pH - self.pH_opt)
    
    def lag_time(self):
        return self.Lag_time_base + self.lag_time_sigma() 
    
    def doubling_time(self):
        r = self.r_eff()
        return np.log(2) / r if r > 0 else np.inf
    
    def N_t(self):
        r = self.r_eff()
        K = self.K_eff()
        lag = self.lag_time()
        return K / (1 + ((K - self.No) / self.No) * np.exp(-r * (self.t - lag)))
    
    def double_time(self):
        r = self.r_eff()
        return np.log(2) / r if r > 0 else np.inf   
    
    def render_N_t(self):
        plt.figure(figsize=(2,1))
        plt.text(0.5, 0.5, r"$ N(t) = \frac{K_{eff}}{1+\frac{K_{eff}-N_0}{N_0} \cdot e^{-r(t - \lambda)}}$", fontsize=12, ha='center', va='center')
        plt.axis('off')
        plt.savefig("appSimulation/equation.png", dpi=100, bbox_inches='tight', pad_inches=0)
        plt.close()
        img = Image.open("appSimulation/equation.png")
        photo = ImageTk.PhotoImage(img)
        return photo

    @staticmethod
    def obj2Dict(ecoli: "Ecoli") -> dict:
        parameters = dict()
        parameters['bacteria'] = ecoli.name
        parameters['T'] = ecoli.T
        parameters['pH'] = ecoli.pH
        parameters['n'] = ecoli.n
        parameters['t_start'] = ecoli.t_start
        parameters['t_end'] = ecoli.t_end
        parameters['t_step'] = ecoli.t_step
        a = Ecoli.__dict__
        for key, value in a.items():
            if  not key.startswith('__') and not callable(value):
                parameters[key] = value
        return parameters

    @staticmethod
    def dict2Obj(ecoli: dict) -> "Ecoli":
        ecoli_obj = Ecoli()
        ecoli_obj.name = ecoli.get('bacteria', ecoli_obj.name)
        ecoli_obj.T = ecoli.get('T', ecoli_obj.T)
        ecoli_obj.pH = ecoli.get('pH', ecoli_obj.pH)
        ecoli_obj.n = ecoli.get('n', ecoli_obj.n)
        ecoli_obj.t_start = ecoli.get('t_start', ecoli_obj.t_start)
        ecoli_obj.t_end = ecoli.get('t_end', ecoli_obj.t_end)
        ecoli_obj.t_step = ecoli.get('t_step', ecoli_obj.t_step)
        a = Ecoli.__dict__
        for key, value in a.items():
            if  not key.startswith('__') and not callable(value):
                setattr(ecoli_obj, key, ecoli.get(key, value))
        return ecoli_obj
    
if __name__ == "__main__":
    params = Ecoli(37.0, 7.0, 1.0, np.arange(0, 10, 0.5))
    N_t = params.N_t()
    print(N_t)
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 6))
    plt.plot(params.t, N_t, marker='o')
    plt.title("Bacterial Growth Simulation")
    plt.xlabel("Time (hours)")
    plt.ylabel("Population")
    plt.grid()
    plt.show()  
