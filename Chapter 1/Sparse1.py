A=[[0,1,0],
        [2,0,0],
        [0,0,5]]
zero=0
nonzero=0
for row in  A :
    for x in  (row) :
        if x==0 :
            zero +=1
        else :
            nonzero +=1
            
if zero > nonzero :
    print("matrix is sparse matrix")
else :
    print("matrix in not sparse matrix")