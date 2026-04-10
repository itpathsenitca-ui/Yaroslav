def checkArea(x,y):
    if x<0 and y<0:
        return
    col = x // 213
    row = y // 160
    return row * 3 + col+1