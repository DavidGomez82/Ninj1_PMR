#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jul 24 15:31:42 2024

@author: davidgomez
"""

#import random
#import math
#import matplotlib.pyplot as plt
import numpy as np
import matplotlib.pyplot as plt
#import pylab as pl
#from scipy import misc
#import os
#from mpl_toolkits.mplot3d import axes3d
from pylab import *
# Scientific libraries
#from scipy.optimize import curve_fit
import xlrd 
import os  


xlrd.xlsx.ensure_elementtree_imported(False, None)
xlrd.xlsx.Element_has_iter = True

%matplotlib inline



#read image 
current_directory = os.getcwd()
ImageName = 'OsmoticShocks_KO_Times.xlsx'
file_path = os.path.join(current_directory, ImageName)
#loc = cv2.imread(file_path,cv2.IMREAD_GRAYSCALE)



#Exel files
#loc = ("/Users/davidgomez/Desktop/Incucyte/OsmoticShocks/Images/DataChristmas/OsmoticShocks_WT_Times.xlsx") 
 


#Exel readers
wb = xlrd.open_workbook(file_path) 

sheet1 = wb.sheet_by_index(0)  
sheet1.cell_value(0, 0) 

time = (sheet1.col_values(1,8,21))


sheet1_control1Rep1 = np.array((sheet1.col_values(2,8,21)))
sheet1_control2Rep1 = np.array((sheet1.col_values(3,8,21)))
sheet1_control3Rep1 = np.array((sheet1.col_values(4,8,21)))

control_Rep1 = np.mean([sheet1_control1Rep1,sheet1_control2Rep1,sheet1_control3Rep1], axis=0)


plt.plot(time,control_Rep1*100,'o-',color='orange')


sheet1_NoShock1Rep1 = np.array(sheet1.col_values(5,8,21))
sheet1_NoShock2Rep1 = np.array(sheet1.col_values(6,8,21))
sheet1_NoShock3Rep1 = np.array(sheet1.col_values(7,8,21))

NoShock_Rep1 = np.mean([sheet1_NoShock1Rep1,sheet1_NoShock2Rep1,sheet1_NoShock3Rep1], axis=0)


plt.plot(time,NoShock_Rep1*100,'o-',color='orange')


sheet1_NoShockCont1Rep1 = np.array(sheet1.col_values(8,8,21))
sheet1_NoShockCont2Rep1 = np.array(sheet1.col_values(9,8,21))
sheet1_NoShockCont3Rep1 = np.array(sheet1.col_values(10,8,21))

controlNoShock_Rep1 = np.mean([sheet1_NoShockCont1Rep1,sheet1_NoShockCont2Rep1,sheet1_NoShockCont3Rep1], axis=0)


plt.plot(time,controlNoShock_Rep1*100,'o-',color='orange')




sheet1_025Hypo_0H_1Rep1 = np.array(sheet1.col_values(17,8,21))
sheet1_025Hypo_0H_2Rep1 = np.array(sheet1.col_values(18,8,21))
sheet1_025Hypo_0H_3Rep1 = np.array(sheet1.col_values(19,8,21))

HypoShock025_0H_Rep1 =np.mean([sheet1_025Hypo_0H_1Rep1,sheet1_025Hypo_0H_2Rep1,sheet1_025Hypo_0H_3Rep1], axis=0)


plt.plot(time,HypoShock025_0H_Rep1*100,'o-',color='red')

sheet1_025Shock_0H_Cont1Rep1 = np.array(sheet1.col_values(20,8,21))
sheet1_025Shock_0H_Cont2Rep1 = np.array(sheet1.col_values(21,8,21))
sheet1_025Shock_0H_Cont3Rep1 = np.array(sheet1.col_values(22,8,21))

HyperShock025_0H_Cont_Rep1 =np.mean([sheet1_025Shock_0H_Cont1Rep1,sheet1_025Shock_0H_Cont2Rep1,sheet1_025Shock_0H_Cont3Rep1], axis=0)

plt.plot(time,HyperShock025_0H_Cont_Rep1*100,'o-',color='red')


sheet1_025Hypo_1H_1Rep1 = np.array(sheet1.col_values(53,8,21))
sheet1_025Hypo_1H_2Rep1 = np.array(sheet1.col_values(54,8,21))
sheet1_025Hypo_1H_3Rep1 = np.array(sheet1.col_values(55,8,21))

HypoShock025_1H_Rep1 =np.mean([sheet1_025Hypo_1H_1Rep1,sheet1_025Hypo_1H_2Rep1,sheet1_025Hypo_1H_3Rep1], axis=0)


plt.plot(time,HypoShock025_1H_Rep1*100,'o-',color='red')


sheet1_025Shock_1H_Cont1Rep1 = np.array(sheet1.col_values(56,8,21))
sheet1_025Shock_1H_Cont2Rep1 = np.array(sheet1.col_values(57,8,21))
sheet1_025Shock_1H_Cont3Rep1 = np.array(sheet1.col_values(58,8,21))

HyperShock025_1H_Cont_Rep1 =np.mean([sheet1_025Shock_1H_Cont1Rep1,sheet1_025Shock_1H_Cont2Rep1,sheet1_025Shock_1H_Cont3Rep1], axis=0)

plt.plot(time,HyperShock025_1H_Cont_Rep1*100,'o-',color='red')



sheet1_025Hypo_3H_1Rep1 = np.array(sheet1.col_values(41,8,21))
sheet1_025Hypo_3H_2Rep1 = np.array(sheet1.col_values(42,8,21))
sheet1_025Hypo_3H_3Rep1 = np.array(sheet1.col_values(43,8,21))

HypoShock025_3H_Rep1 =np.mean([sheet1_025Hypo_3H_1Rep1,sheet1_025Hypo_3H_2Rep1,sheet1_025Hypo_3H_3Rep1], axis=0)


plt.plot(time,HypoShock025_3H_Rep1*100,'o-',color='red')



sheet1_025Shock_3H_Cont1Rep1 = np.array(sheet1.col_values(44,8,21))
sheet1_025Shock_3H_Cont2Rep1 = np.array(sheet1.col_values(45,8,21))
sheet1_025Shock_3H_Cont3Rep1 = np.array(sheet1.col_values(46,8,21))

HyperShock025_3H_Cont_Rep1 =np.mean([sheet1_025Shock_3H_Cont1Rep1,sheet1_025Shock_3H_Cont2Rep1,sheet1_025Shock_3H_Cont3Rep1], axis=0)

plt.plot(time,HyperShock025_3H_Cont_Rep1*100,'o-',color='red')


sheet1_025Hypo_5H_1Rep1 = np.array(sheet1.col_values(29,8,21))
sheet1_025Hypo_5H_2Rep1 = np.array(sheet1.col_values(30,8,21))
sheet1_025Hypo_5H_3Rep1 = np.array(sheet1.col_values(31,8,21))

HypoShock025_5H_Rep1 =np.mean([sheet1_025Hypo_5H_1Rep1,sheet1_025Hypo_5H_2Rep1,sheet1_025Hypo_5H_3Rep1], axis=0)


plt.plot(time,HypoShock025_5H_Rep1*100,'o-',color='red')

sheet1_025Shock_5H_Cont1Rep1 = np.array(sheet1.col_values(32,8,21))
sheet1_025Shock_5H_Cont2Rep1 = np.array(sheet1.col_values(33,8,21))
sheet1_025Shock_5H_Cont3Rep1 = np.array(sheet1.col_values(34,8,21))

HyperShock025_5H_Cont_Rep1 =np.mean([sheet1_025Shock_5H_Cont1Rep1,sheet1_025Shock_5H_Cont2Rep1,sheet1_025Shock_5H_Cont3Rep1], axis=0)

plt.plot(time,HyperShock025_5H_Cont_Rep1*100,'o-',color='red')





sheet1_control1Rep2 = np.array((sheet1.col_values(2,41,54)))
sheet1_control2Rep2 = np.array((sheet1.col_values(3,41,54)))
sheet1_control3Rep2 = np.array((sheet1.col_values(4,41,54)))

control_Rep2 = np.mean([sheet1_control1Rep2,sheet1_control2Rep2,sheet1_control3Rep2], axis=0)


plt.plot(time,control_Rep2*100,'o-',color='red')


sheet1_NoShock1Rep2 = np.array(sheet1.col_values(5,41,54))
sheet1_NoShock2Rep2 = np.array(sheet1.col_values(6,41,54))
sheet1_NoShock3Rep2 = np.array(sheet1.col_values(7,41,54))

NoShock_Rep2 = np.mean([sheet1_NoShock1Rep2,sheet1_NoShock2Rep2,sheet1_NoShock3Rep2], axis=0)


plt.plot(time,NoShock_Rep2*100,'o-',color='red')


sheet1_NoShockCont1Rep2 = np.array(sheet1.col_values(8,41,54))
sheet1_NoShockCont2Rep2 = np.array(sheet1.col_values(9,41,54))
sheet1_NoShockCont3Rep2 = np.array(sheet1.col_values(10,41,54))

controlNoShock_Rep2 = np.mean([sheet1_NoShockCont1Rep2,sheet1_NoShockCont2Rep2,sheet1_NoShockCont3Rep2], axis=0)


plt.plot(time,controlNoShock_Rep2*100,'o-',color='red')




sheet1_025Hypo_0H_1Rep2 = np.array(sheet1.col_values(17,41,54))
sheet1_025Hypo_0H_2Rep2 = np.array(sheet1.col_values(18,41,54))
sheet1_025Hypo_0H_3Rep2 = np.array(sheet1.col_values(19,41,54))

HypoShock025_0H_Rep2 =np.mean([sheet1_025Hypo_0H_1Rep2,sheet1_025Hypo_0H_2Rep2,sheet1_025Hypo_0H_3Rep2], axis=0)


plt.plot(time,HypoShock025_0H_Rep2*100,'o-',color='red')


sheet1_025Shock_0H_Cont1Rep2 = np.array(sheet1.col_values(20,41,54))
sheet1_025Shock_0H_Cont2Rep2 = np.array(sheet1.col_values(21,41,54))
sheet1_025Shock_0H_Cont3Rep2 = np.array(sheet1.col_values(22,41,54))

HyperShock025_0H_Cont_Rep2 =np.mean([sheet1_025Shock_0H_Cont1Rep2,sheet1_025Shock_0H_Cont2Rep2,sheet1_025Shock_0H_Cont3Rep2], axis=0)

plt.plot(time,HyperShock025_0H_Cont_Rep2*100,'o-',color='red')



sheet1_025Hypo_1H_1Rep2 = np.array(sheet1.col_values(53,41,54))
sheet1_025Hypo_1H_2Rep2 = np.array(sheet1.col_values(54,41,54))
sheet1_025Hypo_1H_3Rep2 = np.array(sheet1.col_values(55,41,54))

HypoShock025_1H_Rep2 =np.mean([sheet1_025Hypo_1H_1Rep2,sheet1_025Hypo_1H_2Rep2,sheet1_025Hypo_1H_3Rep2], axis=0)


plt.plot(time,HypoShock025_1H_Rep2*100,'o-',color='red')

sheet1_025Shock_1H_Cont1Rep2 = np.array(sheet1.col_values(56,41,54))
sheet1_025Shock_1H_Cont2Rep2 = np.array(sheet1.col_values(57,41,54))
sheet1_025Shock_1H_Cont3Rep2 = np.array(sheet1.col_values(58,41,54))

HyperShock025_1H_Cont_Rep2 =np.mean([sheet1_025Shock_1H_Cont1Rep2,sheet1_025Shock_1H_Cont2Rep2,sheet1_025Shock_1H_Cont3Rep2], axis=0)

plt.plot(time,HyperShock025_1H_Cont_Rep2*100,'o-',color='red')



sheet1_025Hypo_3H_1Rep2 = np.array(sheet1.col_values(41,41,54))
sheet1_025Hypo_3H_2Rep2 = np.array(sheet1.col_values(42,41,54))
sheet1_025Hypo_3H_3Rep2 = np.array(sheet1.col_values(43,41,54))

HypoShock025_3H_Rep2 =np.mean([sheet1_025Hypo_3H_1Rep2,sheet1_025Hypo_3H_2Rep2,sheet1_025Hypo_3H_3Rep2], axis=0)


plt.plot(time,HypoShock025_3H_Rep2*100,'o-',color='red')

sheet1_025Shock_3H_Cont1Rep2 = np.array(sheet1.col_values(44,41,54))
sheet1_025Shock_3H_Cont2Rep2 = np.array(sheet1.col_values(45,41,54))
sheet1_025Shock_3H_Cont3Rep2 = np.array(sheet1.col_values(46,41,54))

HyperShock025_3H_Cont_Rep2 =np.mean([sheet1_025Shock_3H_Cont1Rep2,sheet1_025Shock_3H_Cont2Rep2,sheet1_025Shock_3H_Cont3Rep2], axis=0)

plt.plot(time,HyperShock025_3H_Cont_Rep2*100,'o-',color='red')


sheet1_025Hypo_5H_1Rep2 = np.array(sheet1.col_values(29,41,54))
sheet1_025Hypo_5H_2Rep2 = np.array(sheet1.col_values(30,41,54))
sheet1_025Hypo_5H_3Rep2 = np.array(sheet1.col_values(31,41,54))

HypoShock025_5H_Rep2 =np.mean([sheet1_025Hypo_5H_1Rep2,sheet1_025Hypo_5H_2Rep2,sheet1_025Hypo_5H_3Rep2], axis=0)


plt.plot(time,HypoShock025_5H_Rep2*100,'o-',color='red')

sheet1_025Shock_5H_Cont1Rep2 = np.array(sheet1.col_values(32,41,54))
sheet1_025Shock_5H_Cont2Rep2 = np.array(sheet1.col_values(33,41,54))
sheet1_025Shock_5H_Cont3Rep2 = np.array(sheet1.col_values(34,41,54))

HyperShock025_5H_Cont_Rep2 =np.mean([sheet1_025Shock_5H_Cont1Rep2,sheet1_025Shock_5H_Cont2Rep2,sheet1_025Shock_5H_Cont3Rep2], axis=0)

plt.plot(time,HyperShock025_5H_Cont_Rep2*100,'o-',color='red')



sheet1_control1Rep3 = np.array((sheet1.col_values(2,100,113)))
sheet1_control2Rep3 = np.array((sheet1.col_values(3,100,113)))
sheet1_control3Rep3 = np.array((sheet1.col_values(4,100,113)))

control_Rep3 = np.mean([sheet1_control1Rep3,sheet1_control2Rep3,sheet1_control3Rep3], axis=0)


plt.plot(time,control_Rep3*100,'o-',color='red')


sheet1_NoShock1Rep3 = np.array(sheet1.col_values(5,100,113))
sheet1_NoShock2Rep3 = np.array(sheet1.col_values(6,100,113))
sheet1_NoShock3Rep3 = np.array(sheet1.col_values(7,100,113))

NoShock_Rep3 = np.mean([sheet1_NoShock1Rep3,sheet1_NoShock2Rep3,sheet1_NoShock3Rep3], axis=0)


plt.plot(time,NoShock_Rep3*100,'o-',color='red')


sheet1_NoShockCont1Rep3 = np.array(sheet1.col_values(8,100,113))
sheet1_NoShockCont2Rep3 = np.array(sheet1.col_values(9,100,113))
sheet1_NoShockCont3Rep3 = np.array(sheet1.col_values(10,100,113))

controlNoShock_Rep3 = np.mean([sheet1_NoShockCont1Rep3,sheet1_NoShockCont2Rep3,sheet1_NoShockCont3Rep3], axis=0)


plt.plot(time,controlNoShock_Rep3*100,'o-',color='red')




sheet1_025Hypo_0H_1Rep3 = np.array(sheet1.col_values(17,100,113))
sheet1_025Hypo_0H_2Rep3 = np.array(sheet1.col_values(18,100,113))
sheet1_025Hypo_0H_3Rep3 = np.array(sheet1.col_values(19,100,113))

HypoShock025_0H_Rep3 =np.mean([sheet1_025Hypo_0H_1Rep3,sheet1_025Hypo_0H_2Rep3,sheet1_025Hypo_0H_3Rep3], axis=0)


plt.plot(time,HypoShock025_0H_Rep3*100,'o-',color='red')

sheet1_025Shock_0H_Cont1Rep3 = np.array(sheet1.col_values(20,100,113))
sheet1_025Shock_0H_Cont2Rep3 = np.array(sheet1.col_values(21,100,113))
sheet1_025Shock_0H_Cont3Rep3 = np.array(sheet1.col_values(22,100,113))

HyperShock025_0H_Cont_Rep3 =np.mean([sheet1_025Shock_0H_Cont1Rep3,sheet1_025Shock_0H_Cont2Rep3,sheet1_025Shock_0H_Cont3Rep3], axis=0)

plt.plot(time,HyperShock025_0H_Cont_Rep3*100,'o-',color='red')



sheet1_025Hypo_1H_1Rep3 = np.array(sheet1.col_values(53,100,113))
sheet1_025Hypo_1H_2Rep3 = np.array(sheet1.col_values(54,100,113))
sheet1_025Hypo_1H_3Rep3 = np.array(sheet1.col_values(55,100,113))

HypoShock025_1H_Rep3 =np.mean([sheet1_025Hypo_1H_1Rep3,sheet1_025Hypo_1H_2Rep3,sheet1_025Hypo_1H_3Rep3], axis=0)


plt.plot(time,HypoShock025_1H_Rep3*100,'o-',color='red')

sheet1_025Shock_1H_Cont1Rep3 = np.array(sheet1.col_values(56,100,113))
sheet1_025Shock_1H_Cont2Rep3 = np.array(sheet1.col_values(57,100,113))
sheet1_025Shock_1H_Cont3Rep3 = np.array(sheet1.col_values(58,100,113))

HyperShock025_1H_Cont_Rep3 =np.mean([sheet1_025Shock_1H_Cont1Rep3,sheet1_025Shock_1H_Cont2Rep3,sheet1_025Shock_1H_Cont3Rep3], axis=0)

plt.plot(time,HyperShock025_1H_Cont_Rep3*100,'o-',color='red')



sheet1_025Hypo_3H_1Rep3 = np.array(sheet1.col_values(41,100,113))
sheet1_025Hypo_3H_2Rep3 = np.array(sheet1.col_values(42,100,113))
sheet1_025Hypo_3H_3Rep3 = np.array(sheet1.col_values(43,100,113))

HypoShock025_3H_Rep3 =np.mean([sheet1_025Hypo_3H_1Rep3,sheet1_025Hypo_3H_2Rep3,sheet1_025Hypo_3H_3Rep3], axis=0)


plt.plot(time,HypoShock025_3H_Rep3*100,'o-',color='red')

sheet1_025Shock_3H_Cont1Rep3 = np.array(sheet1.col_values(44,100,113))
sheet1_025Shock_3H_Cont2Rep3 = np.array(sheet1.col_values(45,100,113))
sheet1_025Shock_3H_Cont3Rep3 = np.array(sheet1.col_values(46,100,113))

HyperShock025_3H_Cont_Rep3 =np.mean([sheet1_025Shock_3H_Cont1Rep3,sheet1_025Shock_3H_Cont2Rep3,sheet1_025Shock_3H_Cont3Rep3], axis=0)

plt.plot(time,HyperShock025_3H_Cont_Rep3*100,'o-',color='red')


sheet1_025Hypo_5H_1Rep3 = np.array(sheet1.col_values(29,100,113))
sheet1_025Hypo_5H_2Rep3 = np.array(sheet1.col_values(30,100,113))
sheet1_025Hypo_5H_3Rep3 = np.array(sheet1.col_values(31,100,113))

HypoShock025_5H_Rep3 =np.mean([sheet1_025Hypo_5H_1Rep3,sheet1_025Hypo_5H_2Rep3,sheet1_025Hypo_5H_3Rep3], axis=0)


plt.plot(time,HypoShock025_5H_Rep3*100,'o-',color='red')

sheet1_025Shock_5H_Cont1Rep3 = np.array(sheet1.col_values(32,100,113))
sheet1_025Shock_5H_Cont2Rep3 = np.array(sheet1.col_values(33,100,113))
sheet1_025Shock_5H_Cont3Rep3 = np.array(sheet1.col_values(34,100,113))

HyperShock025_5H_Cont_Rep3 =np.mean([sheet1_025Shock_5H_Cont1Rep3,sheet1_025Shock_5H_Cont2Rep3,sheet1_025Shock_5H_Cont3Rep3], axis=0)

plt.plot(time,HyperShock025_5H_Cont_Rep3*100,'o-',color='red')
        





Control = [control_Rep1,control_Rep2,control_Rep3]

NoShock = [NoShock_Rep1,NoShock_Rep2,NoShock_Rep3]

NoShock_control = [controlNoShock_Rep1,controlNoShock_Rep2,controlNoShock_Rep3]

HypoShock025_0H = [HypoShock025_0H_Rep1,HypoShock025_0H_Rep2,HypoShock025_0H_Rep3 ]

HypoShock025_0H_control = [HyperShock025_0H_Cont_Rep1,HyperShock025_0H_Cont_Rep2,HyperShock025_0H_Cont_Rep3]
 
HypoShock025_1H = [HypoShock025_1H_Rep1,HypoShock025_1H_Rep2,HypoShock025_1H_Rep3]

HypoShock025_1H_control = [HyperShock025_1H_Cont_Rep1,HyperShock025_1H_Cont_Rep2,HyperShock025_1H_Cont_Rep3]

HypoShock025_3H = [HypoShock025_3H_Rep1,HypoShock025_3H_Rep2,HypoShock025_3H_Rep3]

HypoShock025_3H_control = [HyperShock025_3H_Cont_Rep1,HyperShock025_3H_Cont_Rep2,HyperShock025_3H_Cont_Rep3]

HypoShock025_5H = [HypoShock025_5H_Rep1,HypoShock025_5H_Rep2,HypoShock025_5H_Rep3]

HypoShock025_5H_control = [HyperShock025_5H_Cont_Rep1,HyperShock025_5H_Cont_Rep2,HyperShock025_5H_Cont_Rep3]





data_Shock_Times= [
    #(np.mean(Control, axis=0)*100, np.std(Control, axis=0)*100),
    
    (np.mean(NoShock, axis=0)*100, np.std(NoShock, axis=0)*100),
    
    (np.mean(NoShock_control, axis=0)*100, np.std(NoShock_control, axis=0)*100),
    
    (np.mean(HypoShock025_0H, axis=0)*100, np.std(HypoShock025_0H, axis=0)*100),
    
    (np.mean(HypoShock025_0H_control, axis=0)*100, np.std(HypoShock025_0H_control, axis=0)*100),
    
    (np.mean(HypoShock025_1H, axis=0)*100, np.std(HypoShock025_1H, axis=0)*100),
    
    (np.mean(HypoShock025_1H_control, axis=0)*100, np.std(HypoShock025_1H_control, axis=0)*100),
    
    (np.mean(HypoShock025_3H, axis=0)*100, np.std(HypoShock025_3H, axis=0)*100),
    
    (np.mean(HypoShock025_3H_control, axis=0)*100, np.std(HypoShock025_3H_control, axis=0)*100),
    
    (np.mean(HypoShock025_5H, axis=0)*100, np.std(HypoShock025_5H, axis=0)*100),
    
    (np.mean(HypoShock025_5H_control, axis=0)*100, np.std(HypoShock025_5H_control, axis=0)*100),
        
        ]
labels_Shock_Timesk  = ["No Shock","No Shock control","82 mOsm Shock 0H","82 mOsm Shock 0H control","82 mOsm Shock 1H","82 mOsm Shock 1H control","82 mOsm Shock 3H","82 mOsm Shock 3H control","82 mOsm Shock 5H","82 mOsm Shock 5H control"]   
     
   

    
colors = [
    '#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00',
    '#56B4E9', '#F0E442', '#999999', '#A65628', '#000000',
    '#BEBADA', '#FB8072', '#80B1D3', '#FDB462', '#B3DE69'
]
markers = ['o', 's', '^', 'D', 'v', '>', 'P', 'X', '*', 'h', 'H', 'd', '1', '2', '3']
line_styles = ['-', '--', '-.', ':', '-', '--', '-.', ':', '-', '--', '-.', ':', '-', '--', '-.']
labels = [f'Group {i+1}' for i in range(11)]



# Plot
fig, ax = plt.subplots(figsize=(8, 5.5))  # Larger figure to accommodate legend
for i in range(10):
    y, yerr = data_Shock_Times[i]

    ax.plot(time,y,line_styles[i],marker=markers[i],color=colors[i],label=labels_Shock_Timesk[i])

    ax.fill_between(time, y - yerr, 
                  y + yerr,
                 alpha=0.1, edgecolor=colors[i], facecolor=colors[i],linewidth=1)  





# Labels and layout
ax.spines[['right', 'top']].set_visible(False)
ax.set_ylim([-5, 100])
plt.legend(loc='upper left',ncols=1,frameon=False)
plt.ylabel('Draq7 %',fontsize=18)
plt.yticks(fontsize=16)
plt.xticks(fontsize=16)
plt.xlabel('Time (Hour)',fontsize=18)
plt.vlines(5, 0, 45, color='black',linestyle='dotted', linewidth=3)
plt.vlines(3, 0, 45, color='black',linestyle='dotted', linewidth=3)
plt.vlines(1, 0, 45, color='black',linestyle='dotted', linewidth=3)
plt.vlines(0, 0, 45, color='black',linestyle='dotted', linewidth=3)
plt.tight_layout()

# Save as high-res image
plt.savefig('KODraq7_Times.pdf',format='pdf', dpi=10000)

plt.show()




   




























