#algorithm used to compute the non-dominated points
import math
from sort import mergeSort
def chan_compute(points):
    n=len(points)
    for t in range(1, 1000000000):
        m=min(2**(2**t), n)
        res, partitions, partition_res=partial_hull(points, m)
        if len(res)!=0:
            return res, partitions, partition_res
    
def partial_hull(points, m):
    partitions=[]
    n=len(points)

    #find the topmost extreme point
    topmost=findExtreme(points, 'top')
    
    for i in range(0, n, m):
        partitions.append(points[i:i+m])

    #result for each partition
    partition_res=[]
    for partition in partitions:
        partition_res.append(compute(partition))
    
    #res contains the actual result
    res=[]
    p_k=findExtreme(points, 'right')
    res.append(p_k)
    if p_k[0]==topmost[0] and p_k[1]==topmost[1]:
            return (res, partitions, partition_res)
    
    for k in range(m):
        #q will be a list of points that are the rightmost points that have greater y-coordiante than p_k for each partition
        next=[-1, -1]
        for partition in partition_res:
            p=findNext(p_k, partition)
            if p[0]!=-1: #if there exists a point that is above p_k from the partition
                if next[0]==-1:
                    next=p
                elif p[0]>next[0]:# if p is to the right of next, the we pick p as the next point
                    next=p
                elif p[0]==next[0] and p[1]>next[1]:# break tie by y-coordinate
                    next=p
        if next[0]!=-1:
            p_k=next
        res.append(p_k)
        if p_k[0]==topmost[0] and p_k[1]==topmost[1]:#if p_k is the same as the topmost point, then we know we can stop
            return (res, partitions, partition_res)
    return ([], [], [])
        
        

def findNext(p_k, points):
    '''
        This function is used to find the rightmost point in points that has a greater y-coordinate to p_k using binary search.
        points is already sorted in the direction from bottom right to top left
        A point is returned from this function
    '''
    start=0
    end=len(points)-1

    ans=[-1, -1]
    while(start<=end):
        mid=(start+end)//2
        
        if(points[mid][1]<=p_k[1]):
            start=mid+1
        
        else:
            ans=points[mid]
            end=mid-1
    return ans

def findExtreme(points, direction):
    res=points[0]
    for p in points:
        if direction=='right':
            if p[0]>res[0]:
                res=p
            elif p[0]==res[0] and p[1]>res[1]:
                res=p

        elif direction=='top':
            if p[1]>res[1]:
                res=p
            elif p[1]==res[1] and p[0]>res[0]:
                res=p
    return res

def compute(points):
    #sort points based on x, coordinate in descending order
    #points.sort(key=lambda x: -x[0])
    mergeSort(points, 0, len(points)-1)
    res=[]
    res.append(points[0])
    curidx=0
    for i in range(1, len(points)):
        p=points[i]
        if p[1]>points[curidx][1]:
            res.append(points[i])
            curidx=i
    return res