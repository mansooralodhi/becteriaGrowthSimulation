
import numpy as np
from ecoli import Ecoli as Parameters
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

class Canvas:
    def __init__(self, frame, parameters: Parameters):
        
        fig = self.make_figure(parameters.t, parameters.N_t())
        self.widgets(frame, fig)
        self.widgets_layout()

    def widgets(self, frame, fig):
        self.canvas = FigureCanvasTkAgg(fig, master=frame)
        self.canvas.draw()
        self.toolbar = NavigationToolbar2Tk(self.canvas, frame, pack_toolbar=False)
        self.toolbar.update()
    
    def widgets_layout(self):
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky='nsew')
        self.toolbar.grid(row=1, column=0, sticky='ew')

    def make_figure(self, x, y):
        fig = Figure(figsize=(2, 2), dpi=100, constrained_layout=True)
        ax = fig.add_subplot(111)
        ax.plot(x, y)
        # ax.set_title("Bacterial Growth Simulation")
        ax.set_xlabel("Time (hours)")
        ax.set_ylabel("Population")
        ax.legend(["N(t)"])
        return fig





if __name__ == '__main__':
    y = function(np.asarray([2, 3, 4]), np.arange(1, 12, 0.5))
