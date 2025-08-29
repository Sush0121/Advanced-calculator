print("\nThis Python-based calculator can distinguish between string and numeric inputs. It processes and evaluates float expressions while identifying and handling non-numeric strings. Useful for applications requiring both text recognition and precise float calculations.")
print("This calculator was created by Sushmita")
def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

def div(num1, num2):
    return num1/num2 
def mul(num1, num2):
    return num1*num2

while True: 
    
     num1 =0
     num2 =0
     a = input("\nEnter first number:")
    
     if a.lower() =='exit':
        print("Goodbye")
        break
        

     elif a.isdigit():
         num1 = int(a)  
           
         print("\nThis is a integer")
           
     elif a.replace('.','',1).isdigit and a.count('.') == 1:
         num1 = float(a)
         print("\na is a float value")
         
    
     else:
        print("\na entered is a stringg")
        
        
     b = input("\nEnter second number:")
    
    
     if b.lower() == 'exit':
         print("Goodbye")
         break

     elif b.isdigit():
           num2 = int(b)  
           print("\nthis is a integer")
           
           
     elif b.replace('.','',1).isdigit and b.count('.') == 1:
         num2 = float(b)
         print("\n b is a float")
         
    
     else:
        print("b is a stringg")
     print("The first number entered by you is:",a)
     print("The second number entered by you is:",b)
     
     op = int(input("Please select an operation:\n1.Addition\n2.Subtarction\n3.Multiplication\n4.Division\n\n select an operaction from(1-4):"))
     
     if op == 1 :
         print("\n",num1,"+",num2,"=",add(num1, num2))
         print("The addition of",num1,"and",num2,"is:",add(num1,num2))
         
     elif op == 2:
         print("n",num1, "-", num2, "=", sub(num1, num2))
         print("Subtraction of",num1,"and",num2,"is:",sub(num1,num2))
         
     elif op == 3:
         print("\n",num1, "*", num2, "=", mul(num1, num2))
         print("The multiplication of",num1,"and",num2,"is:",mul(num1,num2))
         
     elif op == 4:
         print("\n",num1, "/", num2, "=", div(num1, num2))
         print("The division of",num1,"and",num2,"is:",div(num1,num2))
     
     
     