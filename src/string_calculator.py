import re
from typing import List


class StringCalculator:
    """
    A string calculator that adds numbers from a string input.
    
    Features:
    - Empty string returns 0
    - Single numbers return their value
    - Comma-separated numbers are added
    - Supports unlimited numbers
    - Supports newlines as delimiters
    - Supports custom delimiters with //[delimiter]\n format
    - Throws exception for negative numbers
    - Ignores numbers greater than 1000 (bonus feature)
    - Supports multi-character delimiters (bonus feature)
    """
    
    DEFAULT_DELIMITERS = [",", "\n"]
    CUSTOM_DELIMITER_PREFIX = "//"
    MAX_NUMBER = 1000
    
    def add(self, numbers: str) -> int:
        """
        Add numbers from a string input.
        
        Args:
            numbers: String containing numbers to add
            
        Returns:
            Sum of all valid numbers
            
        Raises:
            ValueError: If negative numbers are found
        """
        if not numbers:
            return 0
            
        delimiter_pattern, numbers_part = self._parse_input(numbers)
        number_list = self._extract_numbers(numbers_part, delimiter_pattern)
        self._validate_no_negatives(number_list)
        
        # Filter out numbers greater than 1000 (bonus feature)
        valid_numbers = [num for num in number_list if num <= self.MAX_NUMBER]
        
        return sum(valid_numbers)
    
    def _parse_input(self, numbers: str) -> tuple[str, str]:
        """
        Parse input to extract delimiter pattern and numbers part.
        
        Returns:
            Tuple of (delimiter_pattern, numbers_part)
        """
        if not numbers.startswith(self.CUSTOM_DELIMITER_PREFIX):
            # Use default delimiters
            delimiter_pattern = self._create_delimiter_pattern(self.DEFAULT_DELIMITERS)
            return delimiter_pattern, numbers
        
        # Extract custom delimiter
        newline_index = numbers.find('\n')
        if newline_index == -1:
            raise ValueError("Invalid custom delimiter format")
            
        delimiter_definition = numbers[len(self.CUSTOM_DELIMITER_PREFIX):newline_index]
        numbers_part = numbers[newline_index + 1:]
        
        # Parse delimiter definition
        if delimiter_definition.startswith('[') and delimiter_definition.endswith(']'):
            # Multi-character delimiter: //[delimiter]\n or multiple: //[del1][del2]\n
            custom_delimiters = self._parse_bracketed_delimiters(delimiter_definition)
        else:
            # Single character delimiter: //;\n
            custom_delimiters = [delimiter_definition]
        
        # Combine custom delimiters with default delimiters
        all_delimiters = custom_delimiters + self.DEFAULT_DELIMITERS
        delimiter_pattern = self._create_delimiter_pattern(all_delimiters)
        
        return delimiter_pattern, numbers_part
    
    def _parse_bracketed_delimiters(self, delimiter_definition: str) -> List[str]:
        """
        Parse bracketed delimiter definition to extract multiple delimiters.
        
        Example: "[***][%%]" -> ["***", "%%"]
        """
        delimiters = []
        # Find all bracketed delimiters using regex
        bracket_pattern = r'\[([^\]]+)\]'
        matches = re.findall(bracket_pattern, delimiter_definition)
        delimiters.extend(matches)
        return delimiters
    
    def _create_delimiter_pattern(self, delimiters: List[str]) -> str:
        """
        Create a regex pattern for splitting by multiple delimiters.
        """
        # Escape special regex characters and join with OR operator
        escaped_delimiters = [re.escape(delimiter) for delimiter in delimiters]
        return '|'.join(escaped_delimiters)
    
    def _extract_numbers(self, numbers_part: str, delimiter_pattern: str) -> List[int]:
        """
        Extract and convert numbers from the string using the delimiter pattern.
        """
        if not numbers_part:
            return []
            
        # Split by delimiter pattern and convert to integers
        number_strings = re.split(delimiter_pattern, numbers_part)
        numbers = []
        
        for num_str in number_strings:
            num_str = num_str.strip()
            if num_str:  # Skip empty strings
                try:
                    numbers.append(int(num_str))
                except ValueError:
                    # Skip invalid numbers (though kata says we only test valid inputs)
                    continue
                    
        return numbers
    
    def _validate_no_negatives(self, numbers: List[int]) -> None:
        """
        Validate that no negative numbers are present.
        
        Raises:
            ValueError: If negative numbers are found
        """
        negatives = [num for num in numbers if num < 0]
        if negatives:
            negative_str = ', '.join(map(str, negatives))
            raise ValueError(f"negatives not allowed: {negative_str}")


# Example usage and demonstration
if __name__ == "__main__":
    calculator = StringCalculator()
    
    # Test cases to demonstrate functionality
    test_cases = [
        ("", 0),
        ("1", 1),
        ("1,2", 3),
        ("1,2,3,4,5", 15),
        ("1\n2,3", 6),
        ("//;\n1;2", 3),
        ("//[***]\n1***2***3", 6),
        ("//[*][%]\n1*2%3", 6),
        ("2,1001", 2),  # 1001 ignored
        ("1000,2", 1002),  # 1000 is allowed
    ]
    
    print("StringCalculator Test Results:")
    print("=" * 40)
    
    for input_str, expected in test_cases:
        try:
            result = calculator.add(input_str)
            status = "✓" if result == expected else "✗"
            print(f"{status} add('{input_str}') = {result} (expected: {expected})")
        except Exception as e:
            print(f"✗ add('{input_str}') raised: {e}")
    
    # Test negative numbers
    print("\nNegative Number Tests:")
    negative_test_cases = [
        "1,-1,2",
        "-1,-2,-3"
    ]
    
    for input_str in negative_test_cases:
        try:
            result = calculator.add(input_str)
            print(f"✗ add('{input_str}') = {result} (should have thrown exception)")
        except ValueError as e:
            print(f"✓ add('{input_str}') correctly threw: {e}")
