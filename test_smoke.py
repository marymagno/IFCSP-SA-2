import unittest
import tkinter as tk
from main import VehiclePriceDebugApp  # Ensure your filename is main.py

class VehicleAppSmokeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Initialize the toolkit once for the suite."""
        cls.root = tk.Tk()
        cls.app = VehiclePriceDebugApp(cls.root)

    @classmethod
    def tearDownClass(cls):
        """Cleanup after all tests are done."""
        cls.root.destroy()

    def test_app_initialization(self):
        """SMOKE TEST: Does the app object exist?"""
        self.assertIsNotNone(self.app)
        self.assertEqual(self.root.title(), "Vehicle Price Debugger")

    def test_ui_components_exist(self):
        """SMOKE TEST: Are the critical frames created?"""
        self.assertTrue(hasattr(self.app, 'header_frame'))
        self.assertTrue(hasattr(self.app, 'debug_body'))
        self.assertTrue(hasattr(self.app, 'traded_footer'))

    def test_start_state_collapsed(self):
        """SMOKE TEST: Does the app respect the 'Start Collapsed' requirement?"""
        self.assertTrue(self.app.is_collapsed)
        # Verify body is not currently visible
        self.assertFalse(self.app.debug_body.winfo_ismapped())

    def test_calculation_engine_alive(self):
        """SMOKE TEST: Does the basic currency cleaner function?"""
        result = self.app.clean_currency("£100.50")
        self.assertEqual(result, 100.50)

    def test_toggle_action(self):
        """SMOKE TEST: Does clicking toggle change the internal state?"""
        current_state = self.app.is_collapsed
        self.app.toggle_section()
        self.assertNotEqual(self.app.is_collapsed, current_state)
        # Revert for other tests
        self.app.toggle_section()

if __name__ == "__main__":
    unittest.main()