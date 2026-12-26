class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return '0'
      
        hex_chars = '0123456789abcdef'
      
        # List to store hexadecimal digits
        result = []
      
        for position in range(7, -1, -1):
            hex_digit_value = (num >> (4 * position)) & 0xF
          
            if result or hex_digit_value != 0:
                result.append(hex_chars[hex_digit_value])
      
        return ''.join(result)
