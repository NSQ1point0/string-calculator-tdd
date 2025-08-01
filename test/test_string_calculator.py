# test_string_calculator.py
import pytest
from string_calculator import StringCalculator

class TestStringCalculator:
    def setup_method(self):
        """Set up a fresh calculator for each test"""
        self.calculator = StringCalculator()
    
    def test_empty_string_returns_zero(self):
        """Test that empty string returns 0"""
        assert self.calculator.add("") == 0
    
    def test_single_number_returns_value(self):
        """Test that single number returns that number"""
        assert self.calculator.add("1") == 1
        assert self.calculator.add("5") == 5
    
    def test_negative_numbers_raise_exception(self):
        """Test that negative numbers raise exception"""
        with pytest.raises(ValueError, match="negatives not allowed: -1, -3"):
            self.calculator.add("1,-1,2,-3")
