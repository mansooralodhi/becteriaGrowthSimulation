import unittest
import tkinter as tk
from windowMain import MainWindow

class TestSimulationGUI(unittest.TestCase):
    def setUp(self):
        self.app = MainWindow()
        self.app.withdraw() # Hide window during tests

    def tearDown(self):
        self.app.destroy()

    def test_initial_values(self):
        """Verify that Entry fields load with default Specie data."""
        self.assertEqual(self.app.var_bacteria_name.get(), "E.coli")
        self.assertEqual(float(self.app.var_xmin.get()), 0.0)

    def test_parameter_update_loop(self):
        """Verify that changing a slider updates the internal bacteria object."""
        # Simulate moving temperature slider to 45
        self.app.scale_t.set(45)
        # Manually trigger the update (Scale command usually triggers on move)
        self.app.update_parameters()
        self.assertEqual(self.app.bacteria.specie.T, 40.0) # 45

    def test_reset_button(self):
        """Verify the reset function restores defaults."""
        self.app.var_bacteria_name.set("Mutant-X")
        self.app.update_parameters()
        
        self.app.reset_parameters()
        self.assertEqual(self.app.bacteria.specie.name, "E.coli")

    def test_const_var_window_creation(self):
        """Ensure the secondary window opens correctly."""
        self.app.constantvar_window()
        self.assertIsNotNone(self.app.constVarWindow)
        self.assertTrue(self.app.constVarWindow.winfo_exists())

if __name__ == '__main__':
    unittest.main()