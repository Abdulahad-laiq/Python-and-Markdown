 
                # Multi Level Inheritance Example                     

class A:
    varA = "Welcome to class A"

class B:
    varB = "Welcome to class B"

class C(A, B):
    varC = "Welcome to class C"

c1 = C()
print(c1.varA)  # Accessing variable from class A
print(c1.varB)  # Accessing variable from class B       
print(c1.varC)  # Accessing variable from class C    
