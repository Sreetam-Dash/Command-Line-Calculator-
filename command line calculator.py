import math 
print("#########ADVANCED COMMAND LINE CALCULATOR#########")

while True:
 print("1.Addition")
 print("2.Subtraction")
 print("3.Multiplication")
 print("4.Quotient")
 print("5.Remainder")
 print("6.Sine")
 print("7.Cosine")
 print("8.Tangent")
 print("9.Exponent")
 print("10.Square root")
 print("11.EXIT")
 print("HIT 'C' to clear")
 print("########################")

 choice = int(input("Enter your choice:"))
 if choice == 1:
         num1 = input("Enter the first number:")
         
         if num1.upper()== "C":
             continue
        
        
         num1 = int(num1)
           
         num2 = input("Enter the second number:")
         if num2.upper()== "C":
             continue
         
            
         num2 = int(num2)
         
         sum = num1 + num2
         print("The sum of number is =", sum)
         
             

 elif choice == 2:
         num1 = input("Enter the first number:")
         if num1.upper()== "C":
             continue

         num1 = int(num1)
           
         num2 = input("Enter the second number:")
         if num2.upper()== "C":
             continue

         num2 = int(num2)
         diff = num2 - num1
         print("The difference between the second and first number is =", diff)
         
         
 elif choice == 3:
         num1 = input("Enter the first number:")
         if num1.upper()== "C":
             continue

         num1 = int(num1)
           
         num2 = input("Enter the second number:")
         if num2.upper()== "C":
             continue

         num2 = int(num2)
         mult = num1 * num2
         print("The product of both the numbers is", mult)
        

 elif choice == 4:
        num1 = input("Enter the divident number:")
        if num1.upper()== "C":
             continue

        num1 = int(num1)
           
        num2 = input("Enter the divisor number:")
        if num2.upper()== "C":
             continue

        num2 = int(num2)
        quo = num1 // num2
        print("The quotient shall be", quo)
        

 elif choice == 5:
        num1 = input("Enter the divident number:")
        if num1.upper()== "C":
             continue

        num1 = int(num1)
           
        num2 = input("Enter the divisor number:")
        if num2.upper()== "C":
             continue

        num2 = int(num2)
        rem = num1 % num2
        print("Remainder is", rem)

 elif choice == 6:
     angle = float(input("Enter angle in degrees:"))
     res = math.sin(math.radians(angle))
     print("Sin",angle,"=",res)

 elif choice == 7:
     angle = float(input("Enter angle in degrees:"))
     res = math.cos(math.radians(angle))
     print("Cos",angle,"=",res)


 elif choice == 8:
     angle = float(input("Enter angle in degrees:"))
     res = math.tan(math.radians(angle))
     print("Tan",angle,"=",res)

 elif choice == 9:
     num1 = input("Enter the base number:")
         
     if num1.upper()== "C":
             continue
        
        
     num1 = int(num1)
           
     num2 = input("Enter the exponent:")
     if num2.upper()== "C":
         continue
         
            
     num2 = int(num2)
     expo = num1 * num2
     print("The result is", expo)

 elif choice == 10:
     num1 = input("Enter the base number:")
         
     if num1.upper()== "C":
         continue
        
        
         num1 = int(num1)
         sqrt = num1 * 0.5
         print("Square root of", num1, "is", sqrt)
             
 elif choice == 11:
     print("PROGRAMME EXITED SUCCESSFULLY.")
     break

 else:
     print("Invalid entry. Try again.")


     
