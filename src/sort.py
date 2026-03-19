#the sorting algorithm is taken from https://www.geeksforgeeks.org/merge-sort/, I did some modification to satisfy my own needs.
def mergeSort(points, l, r):
    if l<r:
        m=(l+r)//2
        mergeSort(points, l, m)
        mergeSort(points, m+1, r)
        merge(points, l, m, r)

def merge(points, l, m, r):
    n1=m-l+1
    n2=r-m
    
    L=[0]*(n1)
    R=[0]*(n2)
    
    for i in range(0, n1):
        L[i]=points[l+i]

    for j in range(0, n2):
        R[j]=points[m+1+j]

    i=0
    j=0
    k=l

    while i<n1 and j<n2:
        if L[i][0]>R[j][0]:
            points[k]=L[i]
            i+=1
        elif L[i][0]==R[j][0]:
            if L[i][1]>R[j][1]:
                points[k]=L[i]
                i+=1
            else:
                points[k]=R[j]
                j+=1
        else:
            points[k]=R[j]
            j+=1
        k+=1

    while i<n1:
        points[k]=L[i]
        i+=1
        k+=1
    while j<n2:
        points[k]=R[j]
        j+=1
        k+=1
