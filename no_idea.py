# No Idea!
if __name__ == '__main__':
    n, m = map(int, input().split())
    array = input().split()
    A = set(input().split())
    B = set(input().split())
    
    happiness = 0
    for element in array:
        if element in A:
            happiness += 1
        elif element in B:
            happiness -= 1
            
    print(happiness)
