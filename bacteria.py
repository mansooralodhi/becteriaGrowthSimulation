
import numpy as np
from dataclasses import dataclass
import matplotlib.pyplot as plt
from PIL import Image, ImageTk

@dataclass
class Specie:
    name: str = "E.coli"
    T: float = 37.0
    pH: float = 7.0
    n: float = 1.0
    t_start: float = 0.0
    t_end: float = 40.0
    t_step: float = 0.5
    No: float = 0.05
    K_base: float = 2.0
    r_base: float = 0.9
    T_opt: float = 37.0
    T_sigma: float = 4.0
    pH_opt: float = 7.0
    pH_sigma: float = 0.8
    Lag_time_base: float = 0.5

    def __post_init__(self):
        self.t = np.arange(self.t_start, self.t_end, self.t_step)

class Bacteria:

    def __init__(self, specie: Specie) -> list:
        self.specie = specie

    def f_T(self):
        return np.exp( -0.5 * ((self.specie.T - self.specie.T_opt) / self.specie.T_sigma) ** 2)
    
    def f_pH(self):
        return np.exp( -0.5 * ((self.specie.pH - self.specie.pH_opt) / self.specie.pH_sigma) ** 2)
    
    def f_nut(self):
        return self.specie.n
    
    def r_eff(self):
        return self.specie.r_base * self.f_T() * self.f_pH() * self.f_nut()
    
    def K_eff(self):
        return self.specie.K_base * (.5 + .5 * self.f_nut())
    
    def lag_time_sigma(self):
        return 1.5 * (1 - self.specie.n) + 0.05 * abs(self.specie.T - self.specie.T_opt) + 0.2 * abs(self.specie.pH - self.specie.pH_opt)
    
    def lag_time(self):
        return self.specie.Lag_time_base + self.lag_time_sigma() 
    
    def doubling_time(self):
        r = self.r_eff()
        return np.log(2) / r if r > 0 else np.inf
    
    def N_t(self):
        r = self.r_eff()
        K = self.K_eff()
        lag = self.lag_time()
        return K / (1 + ((K - self.specie.No) / self.specie.No) * np.exp(-r * (self.specie.t - lag)))
    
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

    
if __name__ == "__main__":
    params = Bacteria(Specie())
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
