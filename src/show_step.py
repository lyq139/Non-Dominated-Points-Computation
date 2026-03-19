'''
This module is used to show each stage of finding the non-dominated points using a chan-like algorithm
'''
from draw import drawPartition, drawNonDominated
from compute import compute, findNext, findExtreme
import random
t=1
partitions=[]
partition_res=[]
color = []
topmost=None
rightmost=None
P=[]
def nextPartitionStage(ax, points, stage):
    '''
    This function is used to draw the next stage of the partitions
    partition_res are the non_dominated points for each partition
    '''
    global topmost, rightmost, t, P
    m=min(2**(2**t), len(points))
    if stage==0:
        P=[]
        topmost=None
        computePartition(points)

    for i in range(len(partitions)):
        drawPartition(ax, partitions[i], color=color[i])
        drawNonDominated(ax, partition_res[i], color=color[i], ls='dotted')
    
    #if started is false, then we only draw the partitions and not the current result set, this line should only be executed once,
    #which is at the first time the user click next
    if stage>0:
        if not topmost:
            topmost=findExtreme(points, 'top')
            rightmost=findExtreme(points, 'right')
            P.append(rightmost)

        k=len(P)
        m=min(2**(2**t), len(points))
        if k>m:
            t+=1
            return 'FAIL', m
        
        elif k<=m and topmost[0]==P[-1][0] and topmost[1]==P[-1][1]:
            drawNonDominated(ax, P, 'r')
            labelP(ax)
            return 'SUCCESS', m

        drawNonDominated(ax, P, 'r')
        labelP(ax)

        if stage%2==0:
            p_k=P[-1]
            Q=[]#this is set Q in chan's algorithm, which are all the points from each partition that are above p_k and are the closest to p_k
            for partition in partition_res:
                Q.append(findNext(p_k, partition))
            
            drawQ(ax, Q)#mark all points in Q
            P.append(findNextPk(Q))
        stage+=1
    return 'IN PROGRESS', m

def findNextPk(Q):
    if not Q:
        return None
    else:
        ret=Q[0]
        for q in Q:
            if q[0]>ret[0]:
                ret=q
            elif q[0]==ret[0]:
                if q[1]>ret[1]:
                    ret=q
        return ret

def labelP(ax):
    '''
    this function is used to label p1 to p_k
    '''
    for i in range(len(P)):
        p=P[i]
        ax.annotate("p"+str(i+1), (p[0], p[1]))
def drawQ(ax, Q):
    '''
    this function is used to mark point set Q
    '''
    x,y=zip(*Q)
    ax.plot(x, y, 'x', color='black')
def computePartition(points):
    '''
    This function is used to compute the partitions as well as each of their nondominated points
    '''
    global partitions, partition_res
    partitions=[]
    partition_res=[]
    n=len(points)
    m=min(2**(2**t), n)
    for i in range(0, n, m):
        partitions.append(points[i:i+m])
    
    for partition in partitions:
        partition_res.append(compute(partition))

    r=len(partitions)
    for i in range(r):
        color.append('#%06X' % random.randint(0, 0xFFFFFF))