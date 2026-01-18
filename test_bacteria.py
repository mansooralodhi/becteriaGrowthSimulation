import unittest
import numpy as np
from bacteria import Bacteria, Specie

class TestBacteriaLogic(unittest.TestCase):
    def setUp(self):
        # testing framework will automatically call for every single test we run
        # Initialize with default settings
        self.specie = Specie(t_start=0, t_end=10, t_step=1)
        self.bacteria = Bacteria(self.specie)
    
    def tearDown(self):
        # tidies up after the test method has been run:
        return super().tearDown()

    def test_optimal_conditions(self):
        """Test that growth rate modifiers are 1.0 at optimal conditions."""
        self.bacteria.specie.T = self.bacteria.specie.T_opt
        self.bacteria.specie.pH = self.bacteria.specie.pH_opt
        
        self.assertEqual(self.bacteria.f_T(), 1.0)
        self.assertEqual(self.bacteria.f_pH(), 1.0)

    def test_r_eff_calculation(self):
        """Verify that effective growth rate scales with modifiers."""
        self.bacteria.specie.T = self.bacteria.specie.T_opt
        self.bacteria.specie.pH = self.bacteria.specie.pH_opt
        self.bacteria.specie.n = 5.0 # 1.0
        
        expected_r = self.bacteria.specie.r_base
        self.assertAlmostEqual(self.bacteria.r_eff(), expected_r)

    def test_population_growth(self):
        """Ensure N_t returns an array of the correct length and values are positive."""
        n_t_result = self.bacteria.N_t()
        self.assertEqual(len(n_t_result), len(self.bacteria.specie.t))
        self.assertTrue(np.all(n_t_result >= 0))

    def test_doubling_time_zero_rate(self):
        """Test that doubling time is infinite if growth rate is 0."""
        self.bacteria.specie.n = 0
        # If r_base or nutrient is 0, doubling time should be infinity
        self.assertEqual(self.bacteria.doubling_time(), np.inf)

if __name__ == '__main__':
    unittest.main()
