def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if len(a[0])!=len(b):
        return -1
    out=[]
    for row in a:
        temp=0
        for i in range(len(row)):
            temp+=row[i]*b[i]
        out.append(temp)

    return out