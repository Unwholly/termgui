def parse(inp:str)->tuple[str,list[str]]:
    v = ''
    args = []

    is_arg = False
    is_switch = False
    is_switch_2 = False
    is_cmd = True

    for i in inp:
        if is_arg:
            if i == ' ':
                is_arg = False
                args.append(v)
                v = ''
            else:
                v += i
        elif is_switch:
            if i == ' ':
                is_switch = False
            elif i == '-':
                is_switch = False
                is_switch_2 = True
                v = '--'
            else:
                args.append(f'-{i}')
        elif is_switch_2:
            if i == ' ':
                is_switch_2 = False
                args.append(v)
                v = ''
            else:
                v += i
        elif is_cmd:
            if i == ' ':
                is_cmd = False
                cmd = v
                v = ''
            else:
                v += i
        elif i == '-':
            is_switch = True
        elif i != ' ':
            is_arg = True
            v += i
    
    if is_arg or is_switch_2: args.append(v)
    elif is_cmd: cmd = v
    
    return (cmd, args)