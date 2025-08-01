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
        assert self.calculator.add("42") == 42
    
    def test_two_numbers_comma_separated(self):
        """Test that two comma-separated numbers are added"""
        assert self.calculator.add("1,2") == 3
        assert self.calculator.add("3,4") == 7
        assert self.calculator.add("10,20") == 30
    
    def test_multiple_numbers(self):
        """Test unlimited amount of numbers"""
        assert self.calculator.add("1,2,3,4,5") == 15
        assert self.calculator.add("1,2,3,4,5,6,7,8,9,10") == 55
        assert self.calculator.add("0,0,0") == 0
    
    def test_newlines_as_delimiters(self):
        """Test newlines between numbers"""
        assert self.calculator.add("1\n2,3") == 6
        assert self.calculator.add("1\n2\n3") == 6
        assert self.calculator.add("5\n5") == 10
    
    def test_custom_delimiters(self):
        """Test custom delimiters"""
        assert self.calculator.add("//;\n1;2") == 3
        assert self.calculator.add("//|\n1|2|3") == 6
        assert self.calculator.add("//.\n4.5.6") == 15
    
    def test_negative_numbers_exception(self):
        """Test negative numbers throw exception"""
        with pytest.raises(ValueError, match=r"negatives not allowed: -1"):
            self.calculator.add("1,-1,2")
        
        with pytest.raises(ValueError, match=r"negatives not allowed: -1, -3"):
            self.calculator.add("1,-1,2,-3")
        
        with pytest.raises(ValueError, match=r"negatives not allowed: -5"):
            self.calculator.add("-5")
    
    def test_ignore_numbers_greater_than_1000(self):
        """Bonus: Test numbers > 1000 are ignored"""
        assert self.calculator.add("2,1001") == 2
        assert self.calculator.add("1000,2") == 1002  # 1000 is allowed
        assert self.calculator.add("999,1001,1002") == 999
        assert self.calculator.add("2000,3000,5") == 5
    
    def test_multi_character_delimiters(self):
        """Bonus: Test multi-character delimiters"""
        assert self.calculator.add("//[***]\n1***2***3") == 6
        assert self.calculator.add("//[ABC]\n4ABC5ABC6") == 15
        assert self.calculator.add("//[---]\n10---20---30") == 60
    
    def test_multiple_delimiters(self):
        """Bonus: Test multiple delimiters"""
        assert self.calculator.add("//[*][%]\n1*2%3") == 6
        assert self.calculator.add("//[;][|]\n4;5|6") == 15
        assert self.calculator.add("//[***][%%%]\n1***2%%%3") == 6
    
    def test_custom_delimiter_with_default_delimiters(self):
        """Test that custom delimiters work alongside default delimiters"""
        assert self.calculator.add("//;\n1;2,3\n4") == 10
        assert self.calculator.add("//|\n5|6,7") == 18
    
    def test_invalid_custom_delimiter_format(self):
        """Test invalid custom delimiter format raises exception"""
        with pytest.raises(ValueError, match="Invalid custom delimiter format"):
            self.calculator.add("//;1;2")  # Missing newline
    
    def test_empty_numbers_part_with_custom_delimiter(self):
        """Test when numbers part is empty after custom delimiter"""
        assert self.calculator.add("//;\n") == 0
        assert self.calculator.add("//[***]\n") == 0
    
    def test_whitespace_handling(self):
        """Test handling of whitespace in numbers"""
        assert self.calculator.add(" 1 , 2 , 3 ") == 6
        assert self.calculator.add("1, 2 ,3") == 6
        assert self.calculator.add("  5  ") == 5
    
    def test_empty_string_sections(self):
        """Test handling of empty string sections between delimiters"""
        assert self.calculator.add("1,,2") == 3  # Empty section between commas
        assert self.calculator.add("1,\n,2") == 3  # Empty sections with mixed delimiters
        assert self.calculator.add("//;\n1;;2") == 3  # Empty sections with custom delimiter
    
    def test_zero_values(self):
        """Test handling of zero values"""
        assert self.calculator.add("0") == 0
        assert self.calculator.add("0,0,0") == 0
        assert self.calculator.add("0,5,0") == 5
        assert self.calculator.add("//;\n0;0;0") == 0
    
    def test_boundary_value_1000(self):
        """Test boundary value of exactly 1000"""
        assert self.calculator.add("1000") == 1000
        assert self.calculator.add("1000,1000") == 2000
        assert self.calculator.add("1000,1001") == 1000  # 1001 ignored
        assert self.calculator.add("999,1000,1001") == 1999  # Only 1001 ignored
    
    def test_complex_multiple_delimiters(self):
        """Test complex scenarios with multiple delimiters of different lengths"""
        assert self.calculator.add("//[***][%%][^]\n1***2%%3^4") == 10
        assert self.calculator.add("//[LONG][X]\n5LONG6X7") == 18
    
    def test_regex_special_characters_in_delimiters(self):
        """Test delimiters that are special regex characters"""
        assert self.calculator.add("//[*]\n1*2*3") == 6
        assert self.calculator.add("//[+]\n4+5+6") == 15
        assert self.calculator.add("//[.]\n7.8.9") == 24
    
    def test_large_numbers_within_limit(self):
        """Test large numbers within the 1000 limit"""
        assert self.calculator.add("999,500,1") == 1500
        assert self.calculator.add("1000,999,1") == 2000
