import sys
import math

class Ev:
    def ev(self, s):
        self.vars = {}
        lines = [x for x in s.split("\n") if x.strip() != ""]
        pc = 0
        count = 0
        while pc <  len(lines):
            line = lines[pc]
            match line.split(maxsplit=1)[0]:
                case "while":
                    if self.ev_expr(line.split(maxsplit=1)[1])  == 1: pc += 1
                    else:
                        while lines[pc].split(maxsplit=1)[0] != "end": pc += 1
                        pc += 1
                case "end": 
                    while lines[pc].split(maxsplit=1)[0] != "while": pc -= 1
                case _:    
                    (name, _, expr) = line.split(maxsplit=2)
                    self.vars[name] = self.ev_expr(expr)
                    pc += 1
        print(self.vars)
    
    def ev_expr(self, s):
        toks = s.split()
        buffer = []
        stack = []
        for tok in toks:
            if  tok.isdigit(): stack.append(int(tok))
            elif tok in self.vars: stack.append(self.vars[tok])
            else:
                accus = stack.pop()
                nomin = stack.pop()
                match tok:
                    #arithmetic operations
                    case "+": stack.append(nomin + accus)
                    case "-": stack.append(nomin - accus)
                    case "*": stack.append(nomin * accus)
                    case "/": stack.append(nomin / accus)
                    case "%": stack.append(nomin % accus)
                    #comparative operations
                    case ">=":
                        if nomin >= accus: stack.append(1)
                        else: stack.append(0)
                    case "!=": 
                        if nomin != accus: stack.append(1)
                        else: stack.append(0)
                    case "==":
                        if nomin > accus: stack.append(1)
                        else: stack.append(0)
                    case ">":
                        if nomin > accus: stack.append(1)
                        else: stack.append(0)
                    case "<":
                        if nomin < accus: stack.append(1)
                        else: stack.append(0)
                    case "<=":
                        if nomin <= accus: stack.append(1)
                        else: stack.append(0)
                    #trigonometric operations
                    case "sin":
                        stack.append(math.sin(nomin))
                    case "cos":
                        stack.append(math.cos(nomin))
                    case "tan":
                        stack.append(math.tan(nomin))
                    case "acos":
                        stack.append(math.acos(nomin))
                    case "atan":
                        stack.append(math.atan(nomin))
                    case "asin":
                        stack.append(math.asin(nomin))
                    #powers,roots,exponents and truncation 
                    case "cbrt":
                        stack.append(math.cbrt(nomin))
                    case "sqrt":
                        stack.append(math.sqrt(nomin))
                    case "exp":
                        stack.apppend(math.exp(nomin))
                    case "power":
                        stack.append(math.pow(nomin,accus))
                    case "trunc":
                        stack.append(math.trunc(nomin))
                    #Text output 
                    case "yolla": 
                        if accus != 0:  
                            stack.append(chr(nomin)+chr(accus))
                        else:
                            parse = str(nomin) 
                            i = 0 
                            buffer = ""
                            result = ""
                            for i in range(len(parse)):
                                if parse[i] != "0":
                                    buffer += parse[i]
                                else:
                                    result += chr(int(buffer))
                                    buffer = ""
                            stack.append(result)
        return stack[0]
Ev().ev(open(sys.argv[1]).read())
