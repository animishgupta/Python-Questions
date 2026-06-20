# Symmetric Difference
if __name__ == '__main__':
    m = int(input())
    set_a = set(map(int, input().split()))
    n = int(input())
    set_b = set(map(int, input().split()))
    
    sym_diff = set_a.symmetric_difference(set_b)
    for elem in sorted(sym_diff):
        print(elem)
