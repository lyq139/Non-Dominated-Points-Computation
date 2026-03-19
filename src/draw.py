#draw the non-dominated points
def drawNonDominated(ax, res, color, ls="solid"):
    x=[]
    y=[]
    x.extend([res[0][0], res[0][0]])
    y.extend([0, res[0][1]])
    for i in range(len(res)):
        if i<len(res)-1:
            x.extend([res[i][0], res[i+1][0]])
            y.extend([res[i][1], res[i][1]])

            x.extend([res[i+1][0], res[i+1][0]])
            y.extend([res[i][1], res[i+1][1]])

    x.extend([res[-1][0], 0])
    y.extend([res[-1][1], res[-1][1]])
    ax.plot(x, y, color, ls=ls)

    x, y=zip(*res)
    ax.plot(x, y, ".", c=color)

def drawPartition(ax, partition, color):
    x,y=zip(*partition)
    ax.plot(x, y, '.', c=color)
    