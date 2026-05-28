def move(inst):
    if inst == '':
        return ''
    
    if inst[0] == '2':
        return move(inst[1:]+inst[2:])
    
    return inst[0] + move(inst[1:])

print(move('2LRL'))