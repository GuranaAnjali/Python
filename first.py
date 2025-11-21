def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
      if num % i == 0: 
            return False
    return True
inp = int(input("Enter a positive integer: "))
found = False
k = inp + 1
while not found:
    if k % 2 != 0 and k % 3 != 0 and k % 5 != 0:
        if is_prime(k):
            found = True                                                        
            print(k)
    k += 1