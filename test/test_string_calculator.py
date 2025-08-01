def test_edge_cases(self):
    """Test edge cases and boundary conditions"""
    # Test with zeros
    assert self.calculator.add("0,0,0") == 0
    assert self.calculator.add("0,5,0") == 5
    
    # Test boundary number (exactly 1000)
    assert self.calculator.add("1000") == 1000
    assert self.calculator.add("1000,1001") == 1000
    
    # Test empty sections with delimiters
    assert self.calculator.add("1,,2") == 3  # Empty section between commas

def test_complex_custom_delimiters(self):
    """Test complex delimiter scenarios"""
    # Multiple different delimiters
    assert self.calculator.add("//[***][%%%][^^^]\n1***2%%%3^^^4") == 10
    
    # Very long delimiter  
    assert self.calculator.add("//[DELIM]\n1DELIM2DELIM3") == 6
