def get_crease(n,x):

    if n < 1:
        return "Invalid number of folds"

    if x < 1 or x > (2 ** n - 1):
        return "Invalid crease position"
    
    pattern = ["Valley"]

    for i in range(2,n+1):
        opposite = []

        for crease in pattern:
            if crease == "Valley":
                opposite.append("Mountain")
            else:
                opposite.append("Valley")

        opposite.reverse()
        pattern += ["Valley"] + opposite

    return pattern[x-1]