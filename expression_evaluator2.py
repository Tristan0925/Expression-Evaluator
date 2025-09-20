from LLStack import LLStack
import sys

#Tristan Laquindanum #U0088648

def token_class(token): # token method
     if token.upper().isupper() == True:
        raise ValueError('Invalid Input')
     elif token == '(':
        return 'Open'
     elif token == ')':
        return 'Closed'
     elif token == '+':
        return 'Addition'
     elif token == '-':
        return 'Subtraction'
     elif token == '*':
        return 'Multiplication'
     elif token == '/':
        return 'Division'
     elif token == '^':
        return 'Exponent' 
     elif token.isnumeric() == True:
        return 'Integer'
     elif token.find('-') != -1 and token.find('.') == -1:
        if (token.replace('-','',1)).isnumeric() == True:
           return 'Integer'
     elif token.find('.') != -1:
        return 'Float'
     elif token.find('.') != -1 and token.find('-') != -1:
        return 'Float'
     else:
        return ValueError('Invalid Input')
     
def precedence(token): #precedence 
   if token == '(':
      return 1
   elif token == '+' or token == '-':
      return 2
   elif token == '*' or token =='/':
      return 3
   elif token == '^':
      return 4

def power(base, exponent): #exponent function
   if exponent == 0:
      return 1
   else:
      return base * power(base, exponent-1)

   
 

def infix_to_postfix(infix): #algorithm 1
    infix_stack = LLStack()
    operators = set(['+', '-', '*', '/', '^']) # set operators 
    for x in range(len(infix)): 
        if infix[x] == '(': 
            infix_stack.push(x)
        elif infix[x] == ')': 
            try:
                infix_stack.pop()
            except IndexError as error:
                return(f'{error} (Opening Parenthesis Missing)')
    if infix_stack.is_empty() != True: 
        return ValueError('Expression is not well-formed...')
    woo = '' 
    infix = infix.split()
    for x in range(len(infix)): #algorithm 2
        if token_class(infix[x]) == 'Integer' or token_class(infix[x]) == 'Float': 
            woo += infix[x] + ' '
        elif infix[x] == '+' or infix[x] == '-' or infix[x] == '/' or infix[x] == '*' or infix[x] == '^': #if x is operator
           while infix_stack.is_empty() != True and precedence(infix[x]) <=  precedence(infix_stack.head.value):
              woo += infix_stack.head.value + ' '
              infix_stack.pop()
           infix_stack.push(infix[x])
        elif infix[x] == '(':
           infix_stack.push(infix[x])
        elif infix[x] == ')':
         try:
           while infix_stack.head.value != '(':
              woo += infix_stack.head.value + ' '
              infix_stack.pop()
         except:
           if infix_stack.is_empty == True:
              raise ValueError('Balancing error')
         infix_stack.pop()
        else:
           raise ValueError('Invalid Input')
    for x in range(infix_stack.depth()):
       if infix_stack.head.value == '(':
          raise ValueError('Balancing error')
       woo += infix_stack.head.value + ' '
       infix_stack.pop()
    return woo

       

def evaluate(postfix): #algorithm 3
   postfix = postfix.split()
   operators = set(['+', '-', '*', '/', '^']) # set operators
   num_1 = ''
   num_2 = ''
   poststack = LLStack()
   for x in range(len(postfix)):
      if token_class(postfix[x]) == 'Integer':
         poststack.push(int(postfix[x]))
      elif token_class(postfix[x]) == 'Float':
         poststack.push(float(postfix[x]))
      elif token_class(postfix[x]) == 'Addition' or token_class(postfix[x]) == 'Subtraction' or token_class(postfix[x]) == 'Multiplication' or token_class(postfix[x]) == 'Division' or token_class(postfix[x]) == 'Exponent':
        try:
         num_2 = poststack.head.value
         poststack.pop()
         num_1 = poststack.head.value
         poststack.pop()
         if token_class(postfix[x]) == 'Addition':
            poststack.push(num_1 + num_2)
         elif token_class(postfix[x]) == 'Subtraction':
            poststack.push(num_1 - num_2)
         elif token_class(postfix[x]) == 'Multiplication':
            poststack.push(num_1 * num_2)
         elif token_class(postfix[x]) == 'Division':
            poststack.push(num_1 / num_2)
         elif token_class(postfix[x]) == 'Exponent':
            poststack.push(num_1 ** num_2)
        except:
           raise IndexError('Not enough numbers')
      else:
         raise ValueError('Invalid Input')
   return poststack.head.value


user_input = input('Press [x] to exit | Enter an expression: ')
while user_input != 'x':
   try:
      result = evaluate(infix_to_postfix(user_input))
      print(f'Result = {result}')
      user_input = input('Press [x] to exit | Enter an expression: ')
   except:
      print('There seems to be a formatting error in your expression, try again!')
      user_input = input('Press [x] to exit | Enter an expression: ')