# test_hashstakechain.py
"""
Tests for HashStakeChain module.
"""

import unittest
from hashstakechain import HashStakeChain

class TestHashStakeChain(unittest.TestCase):
    """Test cases for HashStakeChain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HashStakeChain()
        self.assertIsInstance(instance, HashStakeChain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HashStakeChain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
