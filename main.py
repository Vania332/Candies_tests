from typing import Union


class Calculator:
    def devide(self, x: Union[int, float], y: Union[int, float]) -> int | float:
        if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise TypeError("Both argument should be numeric") 
        if y == 0:
            raise ZeroDivisionError("Cannot devide by zero")
        return x / y
        
    def add(self, x: Union[int, float], y: Union[int, float]) -> int | float:
        if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise TypeError("Both argument should be numeric") 
        return x + y

