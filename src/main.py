import matplotlib.pyplot as plt
from matplotlib.pyplot import cm
import numpy as np
from matplotlib.widgets import Button, TextBox, RadioButtons
from compute import chan_compute, compute
from draw import drawNonDominated, drawPartition
import time
import random
from show_step import nextPartitionStage

#this is just to set up the canvas
fig=plt.figure()
fig.set_figheight(10)
fig.set_figwidth(10)

shape=(6, 5)
height=50000

axselect=plt.subplot2grid(shape=shape, loc=(5, 0), colspan=1, rowspan=1)
ax1=plt.subplot2grid(shape=shape, loc=(0, 0), colspan=4, rowspan=5)
ax2=plt.subplot2grid(shape=shape, loc=(0, 4), colspan=1, rowspan=1)
ax3=plt.subplot2grid(shape=shape, loc=(1,4), colspan=1, rowspan=1)
axgenerate=plt.subplot2grid(shape=shape, loc=(2, 4), colspan=1, rowspan=1)
axinput=plt.subplot2grid(shape=shape, loc=(3, 4), colspan=1, rowspan=1)
axnext=plt.subplot2grid(shape=shape, loc=(4, 4), colspan=1, rowspan=1)
axtext=plt.subplot2grid(shape=shape, loc=(5, 4), colspan=1, rowspan=1)

# fig, (ax1, ax2) = plt.subplots(1, 2, gridspec_kw={'width_ratios': [4, 1]})
ax1.set_xlim([0, height])
ax1.set_ylim([0, height])

points=[]
n=0
points_to_remove=[]
compute_time=0
algorithm='Chan' #select to use chan or nonchan

stage=0#this is for showing each step of chan's algorithm
status='IN PROGRESS'
t=1
def removeSpines(ax):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])

#add points to the canvas
def onclick(event):
    if event.inaxes in [ax1]:
        points.append([event.xdata, event.ydata])
        temp, = ax1.plot(event.xdata, event.ydata, '.', c='b')
        points_to_remove.append(temp)
        fig.canvas.draw()

def onClickCompute(event):
    global compute_time

    start=time.time()
    if algorithm=='Chan':
        res, partitions, partition_res = chan_compute(points)
    else:
        res=compute(points)

    compute_time=time.time()-start
    axtext.clear()
    removeSpines(axtext)
    axtext.text(0, 0, 'the computation took '+str(round(compute_time*1000, 9))+' ms')
    drawNonDominated(ax1, res, 'red')

def clear(event=None):
    global status, stage
    ax1.clear()
    ax1.set_xlim([0, height])
    ax1.set_ylim([0, height])
    points.clear()
    status='IN PROGRESS'
    stage=0

def generate(event):
    clear(None)
    for i in range(int(n)):
        x=random.uniform(0, height-1000)
        y=random.uniform(0, height-1000)
        points.append([x, y])
    x, y=zip(*points)
    ax1.plot(x, y, ".", c="b")
    

def submit(text):
    global n
    if text.isdigit():
        n=text

def selectAlgorithm(label):
    global algorithm
    algorithm=label

def selectNext(event):
    global stage, status
    if len(points)<=200 and status!='SUCCESS':
        ax1.clear()
        ax1.set_xlim([0, height])
        ax1.set_ylim([0, height])
        status, m=nextPartitionStage(ax1, points, stage)

        if status=='FAIL':
            stage=0
        
        elif status=='IN PROGRESS':
            stage+=1

        if status=='FAIL':
            ax1.annotate(status+" m="+str(m)+" is too small", (18320, 48500))
        else:
            ax1.annotate(status+" m="+str(m), (18320, 48500))

cid=fig.canvas.mpl_connect('button_press_event', onclick)
removeSpines(ax2)
removeSpines(ax3)
removeSpines(axtext)
removeSpines(axnext)
bcompute=Button(ax2, "Compute", color="blue")
bcompute.on_clicked(onClickCompute)

bclear=Button(ax3, "Clear")
bclear.on_clicked(clear)

bgenerate=Button(axgenerate, "Generate", color="red")
bgenerate.on_clicked(generate)

bnext=Button(axnext, 'Next', color="g")
bnext.on_clicked(selectNext)

text_box=TextBox(axinput, "")
text_box.on_submit(submit)

removeSpines(axselect)
radio_button=RadioButtons(axselect, ('Chan', 'Graham'))
radio_button.on_clicked(selectAlgorithm)
figManager = plt.get_current_fig_manager()
figManager.window.state('zoomed')
plt.show()