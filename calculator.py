import math
import json

data = []

file_path = '/workspaces/python-projt/calculations.json'
with open(file_path, 'r') as file:
    try:
        data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = []

def main():
    print(''' ~-----Calculator------~
1. Add
2. Subtract
3. Multiply
4. Divide
5. Power of a number
6. Square root
7. Remainder of a division
8. Rounded division
9. Multiple calculations(not all operations available)
10. Old calculations''')
    while True:
        call_methods()
        again = input('Do you need to go again?(y/n): ')
        if again != 'y':
            break

    with open('/workspaces/python-projt/calculations.json', 'w') as file:
        json.dump(data, file, indent=4)

class BasicCalculator():
    def __init__(self):
        while True:
            try:
                self.num1 = float(input('First number: '))
                self.num2 = input('Second number:(Enter if you do not need it) ')
                if self.num2 == '':
                    self.num2 = None
                else:
                    self.num2 = float(self.num2)
                break
            except ValueError:
                print('Please enter a valid number')

    def add(self):
        if self.num2 is None:
            print('Please write all required numbers.')
            return None
        return self.num1 + self.num2
  
    def subtract(self):
        if self.num2 is None:
            print('Please write all required numbers.')      
            return None
        return self.num1 - self.num2
    
    def multiply(self):
        if self.num2 is None:
            print('Please write all required numbers.')
            return None
        return self.num1 * self.num2

    def divide(self):
        if self.num2 is None:
            print('Please write all required numbers.')  
            return None     
        if self.num2 == 0:
            raise ZeroDivisionError('You cannot divide by 0!')
        return self.num1 / self.num2
    
    def power(self):
        if self.num2 is None:
            print('Please write all required numbers.')
            return None
        return self.num1 ** self.num2

    def sqroot(self):
        if self.num1 < 0:
            print('Square root of negative numbers does not exist.')
            return None
        return math.sqrt(self.num1)
    
    def remainder(self):
        if self.num2 is None:
            print('Please enter all required numbers.')
            return None
        return self.num1 % self.num2
    
    def round_division(self):
        if self.num2 is None:
            print('Please enter all required numbers.')
            return None
        if self.num2 == 0:
            raise ZeroDivisionError('Cannot divide by 0.')
        return self.num1 // self.num2 

class MultipleCalculations:
    def __init__(self):
        allowed_chars = "0123456789+-*/%(). "
        while True: 
            self.expression = input('Write your expression here: ')
            if  all(c in allowed_chars for c in self.expression):
                break
            else:
                print('Please enter a valid expression')
                                
    def multiple_calc(self):
        try: 
            return eval(self.expression)
        except Exception as e:
            print('Invalid expression:', e)
            return None

def call_methods():
    i = input('Which operation do you want to use?(please insert only the number) ')
    if i in ['1', '2', '3', '4', '5', '6', '7', '8']:
        calc = BasicCalculator()

        if i == '1':
            result = calc.add()
            op = '+'
        elif i == '2':
            result = calc.subtract()
            op = '-'
        elif i == '3':
            result = calc.multiply()
            op = 'x'
        elif i == '4':
            result = calc.divide()
            op = '/'
        elif i == '5':
            result = calc.power()
            op = '^'
        elif i == '6':
            result = calc.sqroot()
            op = '√'
        elif i == '7':
            result = calc.remainder()
            op = '%'
        elif i == '8':
            result = calc.round_division()
            op = '//'
        
        if result is not None: 
            if i == '6':
                print(f'{op}{calc.num1} = {result}')
            else:
                print(f'{calc.num1} {op} {calc.num2} = {result}')

        if result is not None:
            calcl = {
                'first': calc.num1,
                'second': calc.num2 if calc.num2 is not None else None, 
                'operator': op,
                'result': result,
                'expression': f'{op}{calc.num1} = {result}' if i == '6' else f'{calc.num1} {op} {calc.num2} = {result}' 
                }
            data.append(calcl)
    elif i == '9':
        method_multiple()
    elif i == '10':
        show_history()
    else:
        print('Please enter a valid input.')

def method_multiple():
    m_calc = MultipleCalculations()
    result = m_calc.multiple_calc()
    print(f'{m_calc.expression} = {result}') 

    if result is not None:
        mult_calc = {
            'whole': m_calc.expression,
            'result': result,
            'expression': f'{m_calc.expression} = {result}'
        }

        data.append(mult_calc)

def show_history():
    try:
        with open('/workspaces/python-projt/calculations.json', 'r') as file:
            material = json.load(file)
            if not material:
                print('No calculations were made.')
            else:
                for clc in material:
                    if 'expression' in clc:
                        print(clc['expression'])
                    elif 'whole' in clc:
                        print(clc['whole'])
    except FileNotFoundError:
        print('File not found')
    except json.JSONDecodeError:
        print('File is empty')

if __name__ == '__main__':
    main()