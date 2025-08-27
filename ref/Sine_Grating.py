from tkinter import *   # Button, Frame, Tk
from screeninfo import get_monitors     # pip install screeninfo in command line first
import sys
import time

i=0
sWidth=[0,0]
sHeight=[0,0]
for monitor in get_monitors():
    sWidth[i] = monitor.width
    sHeight[i] = monitor.height
    print(i, str(sWidth[i]) + 'x' + str(sHeight[i]))
    i+=1
screenQuad=int(sHeight[1]/4)
screenWidth=sWidth[1]
screenHeight=sHeight[1]
root = Tk()
#logoImage = PhotoImage(file='C:\C3_logos\C3Logo1.png')
#root.iconphoto(False, logoImage)
root.title("Gray255") 
yOffset=100
screenN=2   # menu screen size scaling factor (min 2, max 4 for full screen)
menuWidth=int(sWidth[0]*screenN/4)      # menu window width/height
menuHeight=int(sHeight[0]*screenN/4)
menuWidth=1920
menuHeight=1080
xOffset=sWidth[0]-menuWidth-20      # sWidth[0]-menuWidth-20
yOffset=+10    # offset within monitor size
root.geometry(str(menuWidth)+"x"+str(menuHeight)+"+"+str(xOffset)+"+"+str(yOffset))
root.title("Checkered Gray Block Utility")

# ********************** rootCanvas = sub-canvas within root window *********************
subWidth=screenWidth/10; subHeight=screenHeight/10
canvasWidth=int(menuWidth*0.75); canvasHeight=int(menuHeight*0.75) # make this screenN*1/10 of target screen size for simple scaling
rootCanvas = Canvas(root, width=canvasWidth, height=canvasHeight)
rootCanvas.pack()
canvasX=menuWidth-canvasWidth; canvasY=150    # offset within subwindow
rootCanvas.place(x=canvasX, y=canvasY)

line = rootCanvas.create_line(2, 2,canvasWidth, 2,fill='black')
line = rootCanvas.create_line(2, canvasHeight, canvasWidth, canvasHeight,fill='black')
line = rootCanvas.create_line(2, 2, 2, canvasHeight,fill='black')
line = rootCanvas.create_line(canvasWidth, 2, canvasWidth, canvasHeight,fill='black')

onWidth=4; offWidth=4; xPitch=onWidth+offWidth

win1 = Toplevel()
win1.geometry(f"{screenWidth}x{sHeight[1]}+{sWidth[0]}+000") # <- shift window right by sWidth[0] of main monitor
win1.overrideredirect(True)
win1Canvas= Canvas(win1, width=screenWidth, height=sHeight[1])
win1Canvas.pack()
root.focus_set()        # Ensures root window has focus to operate without mouse-click select

counter = IntVar(value=127)
rowM= IntVar(value=4)
colN= IntVar(value=4)
grayLevel=[0, 0 , 0, 0]
grayLevel[0]=255; grayLevel[1]=170; grayLevel[2]=85; grayLevel[3]=0 
delTheta=IntVar(value=10); thetaSteps=IntVar(value=int(180/delTheta.get()))
dwellT=IntVar(value=200)
patternW=IntVar(value=1); patternSp=IntVar(value=1); repeatN=IntVar(value=1)
grayStep=IntVar(value=4); grayWidth=IntVar(value=16)
#onColumn4=IntVar(value=16); offColumn4=IntVar(value=8)
colorSelect = 7  # initialize global variable 1(B) 2(G) 4(R) 7(W)
xmin=0; #xmax=canvasWidth
ymin=0; canvasQuad=int(canvasHeight/4)
#patternGray = [[0 for x in range(128)]]  # dynamically define
patternGray = [0]*200  # max 128
sGray=[0]*4
sGray[0]=IntVar (value=255)
sGray[1]=IntVar (value=170)
sGray[2]=IntVar (value=85)
sGray[3]=IntVar (value=0)
orientIndex=IntVar (value=0) # 0= horizontal, 1= vertical

# ************** Functions & Classes ******************
def exitProgram():
        sys.exit(0)
def rgb2hex(r,g,b):
    return f'#{r:02x}{g:02x}{b:02x}'

def setPattern(cycleM): # cycleM =8
    lineWidth=patternW.get(); lineSpacing=patternSp.get()
    global groupWidth, cI, cM
    cM=cycleM; cycleInt=int(cM/2); cycleMod=cM % 2    # odd/ even
    groupWidth= (lineWidth+lineSpacing)*4    # 4 patterns
    
    for k in range (0, 4):  # maximum of 4 gray level patterns
        pOffset=int((lineWidth+lineSpacing)*k)
        p=(k-cycleInt+cycleM) % 4
        match p:
            case 0:
                cGray=sGray[0].get()
            case 1:
                cGray=sGray[1].get()
            case 2:
                cGray=sGray[2].get()
            case 3:
                cGray=sGray[3].get()
            #print("cycle", cycleM, pOffset, lineWidth, lineSpacing)
        for i in range (pOffset, pOffset+lineWidth):
            if cycleMod==0:
                patternGray[i]=cGray
            else:
                if (lineSpacing>0):
                    patternGray[i]=0 # black spacing
            #print("f ", pOffset, patternGray[i])
        for j in range (pOffset+lineWidth, pOffset+lineWidth+lineSpacing):
            if cycleMod==0:
                patternGray[j]=0  # black spacing
            else:
                if (lineSpacing>0):
                    patternGray[j]=cGray
           # print(patternGray[j])

def patternUpdate(screenW, screenH, canvasN): # add scrollIndex, horizontal or vertical
    grayN=0
    #groupWidth= (liverticalneWidth+lineSpacing)*4    # 4 patterns
    M=int(canvasHeight/groupWidth); N=int(canvasWidth/groupWidth)
    deltaX=screenW/N
    deltaY=screenH/M
    pW=patternW.get(); lS=patternSp.get()
    for j in range (0, M+1): 
        y=j*deltaY
        gOffset=groupWidth*j
        for k in range (0, 4): # gray jumps
            offsetN=k*(pW+lS)
            grayN=patternGray[offsetN]
            gColor=rgb2hex(grayN, grayN, grayN)
            xStart=0; xEnd=canvasWidth
            rootCanvas.create_rectangle(xStart, gOffset+offsetN, xEnd, gOffset+offsetN+pW-1, outline=gColor, fill=gColor)
            grayN=patternGray[offsetN+pW+1]
            gColor=rgb2hex(grayN, grayN, grayN)
            rootCanvas.create_rectangle(xStart, gOffset+offsetN+pW, xEnd, gOffset+offsetN+pW+lS-1, outline=gColor, fill=gColor)
    rootCanvas.update() # Must do this to update screen after each redraw loop completion !!!
    
    M=int(screenHeight/groupWidth); N=int(screenWidth/groupWidth)
    deltaX=screenW/N
    deltaY=screenH/M
    for j in range (0, M+1): 
        y=j*deltaY
        gOffset=groupWidth*j
        for k in range (0, 4): # gray jumps
            offsetN=k*(pW+lS)
            grayN=patternGray[offsetN]
            gColor=rgb2hex(grayN, grayN, grayN)
            xStart=0; xEnd=screenWidth
            win1Canvas.create_rectangle(xStart, gOffset+offsetN, xEnd, gOffset+offsetN+pW-1, outline=gColor, fill=gColor)
            grayN=patternGray[offsetN+pW+1]
            gColor=rgb2hex(grayN, grayN, grayN)
            win1Canvas.create_rectangle(xStart, gOffset+offsetN+pW, xEnd, gOffset+offsetN+pW+lS-1, outline=gColor, fill=gColor)
    win1Canvas.update()
    #print("cycle done ", cM)
            
    
def displayUpdate():
    grayN = counter.get()
    r=int(colorSelect/4)
    g=int(colorSelect/2)-2*r
    b=colorSelect-4*r-2*g
    global hexColor
    hexColor=rgb2hex(r*grayN, g*grayN, b*grayN)
    patternUpdate(canvasWidth, canvasHeight, 0)    # 0 - root  canvasQuad=canvasHeight/4
    
    nn=sGray[0].get()
    tempColor=rgb2hex(nn,nn,nn)
    if nn<128: # or colorSelect==1:
        textColor="white"
    else:
        textColor="black"
    ZoneButtons.zoneA.config(fg=textColor, bg=tempColor)
    nn=sGray[1].get()
    tempColor=rgb2hex(nn,nn,nn)
    if nn<128: # or colorSelect==1:
        textColor="white"
    else:
        textColor="black"
    ZoneButtons.zoneB.config(fg=textColor, bg=tempColor)
    nn=sGray[2].get()
    tempColor=rgb2hex(nn,nn,nn)
    if nn<128: # or colorSelect==1:
        textColor="white"
    else:
        textColor="black"
    ZoneButtons.zoneC.config(fg=textColor, bg=tempColor)
    nn=sGray[3].get()
    tempColor=rgb2hex(nn,nn,nn)
    if nn<128: # or colorSelect==1:
        textColor="white"
    else:
        textColor="black"
    ZoneButtons.zoneD.config(fg=textColor, bg=tempColor)
   # patternUpdate(screenWidth, screenHeight, 1)    # 1 - 2nd screen
def patternCycleSim():
    rN=repeatN.get()
    dTime=dwellT.get()/1000
    for p in range (0, rN):
        for k in range (0,8):   # 4 patterns + 4 spacing
            setPattern(k)
            time.sleep(dTime)
            displayUpdate()
    
def onClickRowInc(event=None):
    rowM.set(rowM.get()+1)
    if rowM.get()>16:
        rowM.set(16)
    displayUpdate()
def onClickRowDec(event=None):
    rowM.set(rowM.get()-1)
    if rowM.get()<1:
        rowM.set(1)
    displayUpdate()
def onClickColInc(event=None):
    colN.set(colN.get()+1)
    if colN.get()>16:
        colN.set(16)
    displayUpdate()
def onClickColDec(event=None):
    colN.set(colN.get()-1)
    if colN.get()<1:
        colN.set(1)
    displayUpdate()
        
def onClickUp(event=None):
    if counter.get()==0 and rowM.get()>1:
        counter.set(counter.get()+(rowM.get()-1))
    else:
        counter.set(counter.get()+rowM.get())
    if counter.get()>255:
        counter.set(0)
    displayUpdate()
    
def onClickDown(event=None):
    if counter.get()>0 and counter.get()<rowM.get():
        counter.set(counter.get()-(rowM.get()-1))
    else:
        counter.set(counter.get()-rowM.get())
    if counter.get()<0:
        counter.set(255)
    displayUpdate()    
    
def enterUpdate(event=None):        # event handle for when gray level is manually entered with <Carriage Return>
    grayLevel[0]=sGray[0].get()
    grayLevel[1]=sGray[1].get()
    grayLevel[2]=sGray[2].get()
    grayLevel[3]=sGray[3].get()
    setPattern(0)
    displayUpdate()

def setHorizontal(event=None):
    orientIndex.set(0)
    ZoneButtons.horizButton.config(bg='black', fg='white')
    ZoneButtons.vertButton.config(bg='gray80', fg='black')

def setVertical(event=None):
    orientIndex.set(1)
    ZoneButtons.horizButton.config(bg='gray80', fg='black')
    ZoneButtons.vertButton.config(bg='black', fg='white')
    
def delThetaInc(event=None):
    delTheta.set(delTheta.get()+1)
    if delTheta.get()>180:
        delTheta.set(180)
    while (180 % (delTheta.get()))>0:
        delTheta.set(delTheta.get()+1)
    thetaSteps.set(int(180/delTheta.get()))
    displayUpdate()
    
def delThetaDec(event=None):
    delTheta.set(delTheta.get()-1)
    if delTheta.get()<1:
        delTheta.set(1)
    while (180 % (delTheta.get()))>0:
        delTheta.set(delTheta.get()-1)
    thetaSteps.set(int(180/delTheta.get()))
    displayUpdate()
    
def dwellTInc(event=None):
    dwellT.set(dwellT.get()+10)
    if dwellT.get()>1000:
        dwellT.set(1000)
    displayUpdate()
    
def dwellTDec(event=None):
    dwellT.set(dwellT.get()-10)
    if dwellT.get()<10:
        dwellT.set(10)
    displayUpdate()
        
def patternWInc(event=None):
    patternW.set(patternW.get()+1)
    if patternW.get()>20:
        patternW.set(20)
    setPattern(0)
    displayUpdate()
    
def patternWDec(event=None):
    patternW.set(patternW.get()-1)
    if patternW.get()<1:
        patternW.set(1)
    setPattern(0)
    displayUpdate()

def patternSpInc(event=None):
    patternSp.set(patternSp.get()+1)
    if patternSp.get()>20:
        patternSp.set(20)
    setPattern(0)
    displayUpdate()
    
def patternSpDec(event=None):
    patternSp.set(patternSp.get()-1)
    if patternSp.get()<0:
        patternSp.set(0)
    setPattern(0)
    displayUpdate()
    
def repeatNInc(event=None):
    repeatN.set(repeatN.get()+1)
    if repeatN.get()>255:
        repeatN.set(255)
    displayUpdate()
    
def repeatNDec(event=None):
    repeatN.set(repeatN.get()-1)
    if repeatN.get()<1:
        repeatN.set(1)
    displayUpdate()
    
def grayStepInc(event=None):
    grayStep.set(int((grayStep.get())*2))
    if grayStep.get()>64:
        grayStep.set(1)
    displayUpdate()
    
def grayStepDec(event=None):
    grayStep.set(int((grayStep.get())/2))
    if grayStep.get()<1:
        grayStep.set(64)
    displayUpdate()
    
def grayWidthInc(event=None):
    grayWidth.set(int((grayWidth.get())*2))
    if grayWidth.get()>64:
        grayWidth.set(1)
    displayUpdate()
    
def grayWidthDec(event=None):
    grayWidth.set(int((grayWidth.get())/2))
    if grayWidth.get()<1:
        grayWidth.set(64)
    displayUpdate()
    
def writeToEEPROM():
    a=1
    # insert serial output commands to store parameters to EEPROM of MCU
    
class MenuButtons:
    hexColor="white"
    def __init__(self, master):        # __init__(className, variable)
        self.keyIndex1 = Label(root, text="Esc (Quit)", justify="left",font=('Arial', 10))
        
        x1=50
        self.keyIndex1.place(x=x1-10, y=25)

        master.bind('<Right>', lambda event: onClickColInc())
        master.bind('<Left>', lambda event: onClickColDec())
        master.bind('<Up>', lambda event: onClickRowInc())
        master.bind('<Down>', lambda event: onClickRowDec())
        master.bind('<Escape>', lambda event: exitProgram())
        master.bind('<Return>', lambda event: enterUpdate())    # Entry updates
        
        displayUpdate()    
        
class ZoneButtons:
    hexColor="white"
    def __init__(self, master):        # __init__(className, variable)   
        self.deltaAng = Label(root, text="Dq :", height=1, anchor="e", font=('Symbol', 11))
        self.thetaLabel = Entry(root, textvariable=delTheta, justify="center", font=('Arial', 10)) # handled by <CR> enterUpdate() below
        self.deltaAnga = Label(root, text="deg.", height=1, anchor="w", font=('Arial', 11))
        self.piStep = Label(root, text="Steps / Pi Rotation :", height=1, anchor="e", font=('Arial', 10))
        self.piStepN = Label(root, textvariable=thetaSteps, height=1, anchor="e", font=('Arial', 11))
        self.deltaAnga = Label(root, text="deg.", height=1, anchor="w", font=('Arial', 11))
        
        self.dwellT = Label(root, text="Dwell Time :", height=1, anchor="e", font=('Arial', 11))
        self.dwellTime = Entry(root, textvariable=dwellT, justify="center", font=('Arial', 10))
        self.dwellTa = Label(root, text="msec.", height=1, anchor="w", font=('Arial', 11))
        self.direction = Label(root, text="Direction :", height=1, anchor="e", font=('Arial', 11))
        # 'Entry' boxes handled by <CR> enterUpdate() below
        self.repeat = Label(root, text="Repeat :", height=1, anchor="e", font=('Arial', 11))
        self.repeata = Label(root, text="times", height=1, anchor="w", font=('Arial', 11))

        self.lineWidth = Label(root, text="Width :", height=1, anchor="e", font=('Arial', 11))
        self.lineWidtha = Label(root, text="pixels", height=1, anchor="w", font=('Arial', 11))
        self.lineWidthLabel = Entry(root, textvariable=patternW, justify="center", font=('Arial', 10))
        
        self.spacing = Label(root, text="Spacing :", height=1, anchor="e", font=('Arial', 11))
        self.spacinga = Label(root, text="pixels", height=1, anchor="w", font=('Arial', 11))
        self.spacingLabel = Entry(root, textvariable=patternSp, justify="center", font=('Arial', 10))
        
        self.upButton0 = Button(root,text="▲",activebackground='gray64', bg='gray80', fg='black', command=delThetaInc, font=('Arial', 9)) 
        self.downButton0 = Button(root,text="▼",activebackground='gray64', bg='gray80', fg='black', command=delThetaDec, font=('Arial', 9))
        self.downButton1 = Button(root,text="▼",activebackground='gray64', bg='gray80', fg='black', command=dwellTDec, font=('Arial', 9)) 
        self.upButton1 = Button(root,text="▲",activebackground='gray64', bg='gray80', fg='black', command=dwellTInc, font=('Arial', 9))
        
        self.upButton3 = Button(root,text="▲",activebackground='gray64', bg='gray80', fg='black', command=repeatNInc, font=('Arial', 9))
        self.downButton3 = Button(root,text="▼",activebackground='gray64', bg='gray80', fg='black', command=repeatNDec, font=('Arial', 9)) 
        self.repeatNLabel = Entry(root, textvariable=repeatN, justify="center", font=('Arial', 10))
        
        self.cwButton = Button(root,text="CW", bg='black', fg='white', font=('Arial', 11))        
        self.ccwButton = Button(root,text="CCW", bg='gray80', fg='black', font=('Arial', 11))   
        self.upButton4 = Button(root,text="▲",activebackground='gray64', bg='gray80', fg='black', command=patternWInc, font=('Arial', 9)) 
        self.downButton4 = Button(root,text="▼",activebackground='gray64', bg='gray80', fg='black', command=patternWDec, font=('Arial', 9))
        self.upButton5 = Button(root,text="▲",activebackground='gray64', bg='gray80', fg='black', command=patternSpInc, font=('Arial', 9)) 
        self.downButton5 = Button(root,text="▼",activebackground='gray64', bg='gray80', fg='black', command=patternSpDec, font=('Arial', 9))
        
        self.verifyButton = Button(root,text="Verify", bg='black', fg='white', font=('Arial', 10), command=patternCycleSim)        
        self.storeButton = Button(root,text="Store", bg='gray80', fg='black', font=('Arial', 10), command=writeToEEPROM) 
        
        dx=200; dx1=90; dy=80; dy2=15
        x0=450; x1=15; y0=80; dy1=100
        x2=150; x3=1000
        lw=175; bw=50
        self.verifyButton.place(x=x3+50, y=y0, width=150, height=50)
        self.storeButton.place(x=150+x3+dx1, y=y0, width=150, height=50)
        
        self.deltaAng.place(x=x1, y=y0+dy1+dy*0, width=lw, height=30)
        self.thetaLabel.place(x=x2+50, y=y0+dy1+dy*0, width=bw, height=30)
        self.piStep.place(x=x1+50, y=y0+dy1+dy*1, width=250, height=30)
        self.piStepN.place(x=x2+dx, y=y0+dy1+dy*1, width=bw, height=25)
        self.deltaAnga.place(x=x1+235, y=y0+dy1+dy*0, width=lw, height=30)
        self.downButton0.place(x=x2+dx, y=y0+dy1+dy2+dy*0, width=bw, height=25)
        self.upButton0.place(x=x2+dx, y=y0+dy1-dy2+dy*0, width=bw, height=25)
        
        self.dwellT.place(x=x1, y=y0+dy1+dy*2, width=lw, height=30)
        self.dwellTime.place(x=x2+40, y=y0+dy1+dy*2, width=60, height=30)
        self.dwellTa.place(x=x1+235, y=y0+dy1+dy*2, width=lw, height=30)
        self.downButton1.place(x=x2+dx, y=y0+dy1+dy2+dy*2, width=bw, height=25)
        self.upButton1.place(x=x2+dx, y=y0+dy1-dy2+dy*2, width=bw, height=25)
        
        self.repeat.place(x=x1, y=y0+dy1+dy*3, width=lw, height=30)
        self.repeatNLabel.place(x=x2+50, y=y0+dy1+dy*3, width=bw, height=30)
        self.repeata.place(x=x1+235, y=y0+dy1+dy*3, width=lw, height=30)
        self.downButton3.place(x=x2+dx, y=y0+dy1+dy2+dy*3, width=bw, height=25)
        self.upButton3.place(x=x2+dx, y=y0-dy2+dy1+dy*3, width=bw, height=25)
         
        self.direction.place(x=x1, y=y0+dy1+dy*4, width=lw, height=30)
        self.cwButton.place(x=x2+50, y=y0+dy1+dy*4, width=75, height=40)
        self.ccwButton.place(x=x2+150, y=y0+dy1+dy*4, width=75, height=40)
        
        self.lineWidth.place(x=x1, y=y0+dy1+dy*5, width=lw, height=30)
        self.lineWidthLabel.place(x=x2+50, y=y0+dy1+dy*5, width=bw, height=30)
        self.lineWidtha.place(x=x1+235, y=y0+dy1+dy*5, width=lw, height=30)
        self.downButton4.place(x=x2+dx, y=y0+dy1+dy2+dy*5, width=bw, height=25)
        self.upButton4.place(x=x2+dx, y=y0-dy2+dy1+dy*5, width=bw, height=25)
        
        self.spacing.place(x=x1, y=y0+dy1+dy*6, width=lw, height=30)
        self.spacingLabel.place(x=x2+50, y=y0+dy1+dy*6, width=bw, height=30)
        self.spacinga.place(x=x1+235, y=y0+dy1+dy*6, width=lw, height=30)
        self.downButton5.place(x=x2+dx, y=y0+dy1+dy2+dy*6, width=bw, height=25)
        self.upButton5.place(x=x2+dx, y=y0-dy2+dy1+dy*6, width=bw, height=25)
        
    horizButton = Button(root,text="가로", command=setHorizontal, bg='black', fg='white', font=('Arial', 10, 'bold'))        
    vertButton = Button(root,text="새로", command=setVertical, bg='gray80', fg='black', font=('Arial', 10, 'bold'))
    
    
    zoneA = Entry(root, textvariable=sGray[0], fg='white', bg='white', bd=1,relief="solid", justify="center", font=('Symbol', 11))
    #self.thetaLabel = Entry(root, textvariable=gray0, justify="center", font=('Arial', 10))
    nn=170
    aa=rgb2hex(nn, nn, nn)
    zoneB = Entry(root, textvariable=sGray[1], fg='white', bg=aa, bd=1,relief="solid", justify="center", font=('Symbol', 11))
    nn=85
    aa=rgb2hex(nn, nn, nn)
    zoneC = Entry(root, textvariable=sGray[2], bg=aa, bd=1,relief="solid", justify="center", font=('Symbol', 11))
    zoneD = Entry(root, textvariable=sGray[3], bg='black', bd=1,relief="solid", justify="center", font=('Symbol', 11))
    ww=400; hh=40; dy3=300
    
    horizButton.place(x=75, y=80, width=150, height=50)
    vertButton.place(x=250, y=80, width=150, height=50)
    zoneA.place(x=20, y=canvasY+dy3+60*5, width=ww, height=hh)
    zoneB.place(x=20, y=canvasY+dy3+60*6, width=ww, height=hh)
    zoneC.place(x=20, y=canvasY+dy3+60*7, width=ww, height=hh)
    zoneD.place(x=20, y=canvasY+dy3+60*8, width=ww, height=hh)
    
        
    def rStart(iself):  #alternate: def rStart(iself, _event=None):   # _event=None to prevent warnings
        global colorSelect
        colorSelect=4
        displayUpdate()
    
# ************** Functions End ******************
setPattern(0)    # execute first to ensure displayUpdate() and patternUpdate() has parameters to executes properly
displayUpdate()
rootButtons = MenuButtons(root)
rootZoneButtons = ZoneButtons(root)
root.mainloop()