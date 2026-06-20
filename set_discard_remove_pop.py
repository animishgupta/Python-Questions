# Set .discard(), .remove() & .pop()
if __name__ == '__main__':
    n = int(input())
    s = set(map(int, input().split()))
    num_commands = int(input())
    
    for _ in range(num_commands):
        command = input().split()
        if command[0] == 'pop':
            if s:
                s.pop()
        elif command[0] == 'remove':
            try:
                s.remove(int(command[1]))
            except KeyError:
                pass
        elif command[0] == 'discard':
            s.discard(int(command[1]))
            
    print(sum(s))
