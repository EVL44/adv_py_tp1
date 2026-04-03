#Question 1
def is_even(n):
    if isinstance(n, int):
        if( n%2 == 0 ):
            return True
        else:
            return False
    else:
        return None

#Question 2
def sum_list(values):
    sum = 0
    for i in values:
        if isinstance(i, int):
            sum += i
    return sum

#Question 3
def max_list(values):
    max = 0
    for i in values:
        if isinstance(i, int):
            if( i > max ):
                max = i
    return max

def main():
    print(is_even(1))
    list = [11, 1, 7, 9, 'hi']
    print(sum_list(list))
    print(max_list(list))
    

if __name__=="__main__":
    main()