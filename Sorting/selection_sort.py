def Ssort(L):
    # Selection Sort algorithm
    for i in range(len(L)):                 
        s = L[i]                            
        p = i                               

        for j in range(i + 1, len(L)):        
            if L[j] < s:                      
                s = L[j]                      
                p = j                         

        L[i], L[p] = L[p], L[i]

    print("Sorted List:", L)                 

# Function call
L = []
m = int(input("Enter size of List: "))       

for k in range(m):                           
    n = int(input(f"Enter element {k+1}: "))
    L.append(n)

Ssort(L)                                     