# Bacterial Growth Simulation

A Python-based graphical application designed to simulate and visualize bacterial population growth over time. The project uses a modified logistic growth model that responds to environmental factors like temperature, pH levels, and nutrient availability.

## Application Preview

![Bacterial Growth Simulation user interface](ui.png)

## Features

* **Interactive Simulation**: Adjust temperature, pH, and nutrient levels in real-time using sliders to observe their impact on the growth curve.
* **Dynamic Graphing**: Visualizes the population $N(t)$ using Matplotlib integrated directly into the Tkinter interface.
* **Biological Modeling**:
    * **Environmental Modifiers**: Uses Gaussian functions to simulate growth inhibition when conditions deviate from optimal $T$ or $pH$.
    * **Nutrient Dynamics**: Nutrient levels affect both the effective growth rate ($r_{eff}$) and the carrying capacity ($K_{eff}$).
    * **Dynamic Lag Phase**: Calculates a lag time ($\lambda$) based on environmental stress.
* **Data Management**: 
    * **Export**: Save your current simulation parameters to a text file.
    * **Import**: Load previously saved configurations to reproduce specific simulations.

---

## Mathematical Model

The simulation is built on the following logistic growth equation:

$$N(t) = \frac{K_{eff}}{1 + \left(\frac{K_{eff} - N_0}{N_0}\right) e^{-r_{eff}(t - \lambda)}}$$

### Key Calculations:
* **Temperature Modifier ($f_T$):** $\exp(-0.5 \cdot (\frac{T - T_{opt}}{T_{\sigma}})^2)$
* **pH Modifier ($f_{pH}$):** $\exp(-0.5 \cdot (\frac{pH - pH_{opt}}{pH_{\sigma}})^2)$
* **Effective Growth Rate ($r_{eff}$):** $r_{base} \cdot f_T \cdot f_{pH} \cdot n$
* **Effective Carrying Capacity ($K_{eff}$):** $K_{base} \cdot (0.5 + 0.5n)$

---

## Installation & Running the Application

### Prerequisites
* **Python 3.x**
* **Required Libraries**: `numpy`, `matplotlib`, `Pillow`

### Run Application
1.  **Ensure all files are in the same directory**: `main.py`, `bacteria.py`, `canvas.py`, `windowMain.py`, and `windowConstVar.py`.
2.  **Install dependencies**:
    ```bash
    pip install numpy matplotlib Pillow
    ```
3.  **Launch the program**:
    ```bash
    python main.py
    ```
    *The application will initialize the `MainWindow` and display the default E.coli simulation.*

---

## Usage

### 1. Adjusting the Environment
* **Temperature**: Move the "Temperature" slider (20°C to 60°C). The growth curve updates automatically as $r_{eff}$ changes.
* **pH Level**: Adjust the "pH Level" slider (3.0 to 9.0).
* **Nutrients**: Use the "Nutrient Level" slider (0.0 to 1.0) to see how resource scarcity affects both growth speed and final population size.

### 2. Setting the Timeline
* Enter values into the **Time Range (H)** boxes (e.g., 0 to 40) for $t_{start}$ and $t_{end}$.
* Press **Enter** on your keyboard while the cursor is in the box to refresh the graph with the new time scale.

### 3. Managing Biological Constants
* Click the **Constant Parameters** button to open a sub-window.
* Modify base values like Initial Population ($N_0$), Base Carrying Capacity ($K_{base}$), Base Growth Rate ($r_{base}$), or Optimal Temperature ($T_{opt}$).
* Click **Apply** in the sub-window to update the main simulation and recalculate the growth curve.

### 4. Saving and Loading
* **Export to CSV**: Choose a folder to save your current settings as `parameters_export.txt`.
* **Import from CSV**: Select a previously saved `.txt` file to instantly restore all parameters.
* **Reset Parameters**: Click this to return all sliders and constants to the default settings defined in the `Specie` dataclass.

---

## File Structure

* **main.py**: Entry point; starts the Tkinter main loop.
* **bacteria.py**: The mathematical engine containing growth logic and modifiers.
* **windowMain.py**: The primary user interface with sliders and buttons.
* **windowConstVar.py**: A specialized window for fine-tuning biological constants.
* **canvas.py**: Handles the embedding of Matplotlib plots into the Tkinter GUI.
