def calc(op, *args):
    if len(args) == 0:
        return None
    elif len(args) > 1:
        if op == "sum":
            res = 0
            for i in args:
                if isinstance(i, int):
                    res += i
            return res
        elif op == "prod":
            res = 1
            for i in args:
                if isinstance(i, int):
                    res *= i
            return res
        elif op == "min":
            res = args[0]
            for i in args:
                if res > i:
                    if isinstance(i, int):
                        res = i
            return res
        elif op == "max":
            res = args[0]
            for i in args:
                if res < i:
                    if isinstance(i, int):
                        res = i
            return res
        else: 
            return None


def main():
   list = [12, 11 , 0 , 100 , 99]
   print(calc("sum", *list))
   print(calc("prod", *list))
   print(calc("min", *list))
   print(calc("max", *list))

if __name__=="__main__":
    main()