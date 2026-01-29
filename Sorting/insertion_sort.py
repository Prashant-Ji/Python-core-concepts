def Isort(L):
    # Insertion Sort Algorithm
    for i in range(1, len(L)):           
        temp = L[i]                      
        j = i - 1                        
        
        while j >= 0 and L[j] > temp:
            L[j + 1] = L[j]
            j -= 1

        L[j + 1] = temp                  

    print("Sorted List:", L)              

# Function call
L = []
m = int(input("Enter size of List: "))

for k in range(m):
    n = int(input(f"Enter element {k+1}: "))
    L.append(n)

Isort(L)
