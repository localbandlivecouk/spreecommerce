# test_spreecommerce.py
"""
Tests for spreecommerce module.
"""

import unittest
from spreecommerce import spreecommerce

class Testspreecommerce(unittest.TestCase):
    """Test cases for spreecommerce class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = spreecommerce()
        self.assertIsInstance(instance, spreecommerce)
        
    def test_run_method(self):
        """Test the run method."""
        instance = spreecommerce()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
