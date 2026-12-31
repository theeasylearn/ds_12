import matplotlib.pyplot as plt 
# match_no = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
overs = list(range(1,21)) #create list
print(overs)
sri_lanka = [10,15,20,30,40,50,70,80,85,100,120,140,160,180,200,205,210,220,221,225]
india = [25,45,60,75,90,110,115,120,130,140,150,160,180,200,220,225,230,240,250,270]
runs = list(range(0,300,10))
fig, ax  = plt.subplots(figsize=(15,9))
ax.plot(overs,india,label='india',color='orange')
ax.plot(overs,sri_lanka,marker='o',label='sri lanka',color='blue')
ax.set(title='last t20 score',xlabel='Overs',ylabel='Runs')
ax.legend(loc='best',title='Score')
ax.set_xticks(overs)
ax.set_xticklabels(str(over) + " ov" for over in overs)
ax.set_yticks(runs)
ax.set_yticklabels(str(run) + " runs" for run in runs)
ax.grid()
plt.show()

