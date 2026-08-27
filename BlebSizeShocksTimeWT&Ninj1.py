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

import seaborn as sns
  
%matplotlib inline


#WT_NoShock = []

time =[8,7,6,5,4,3,2,1]



data_Times= [
        np.array(time)-1,
        np.array(time)-2,
        np.array(time)-4,
        np.array(time)-6,
        np.array(time)-1,
        np.array(time)-2,
        np.array(time)-4,
        np.array(time)-6,
        
        ]

###### OSMOTIC SHOC HERE WAS 0.25 


###### REP1 DATA

WT_AS_0h_Rep1 = np.array([66.64471795,60.91073171,59.50112195,59.02042857,53.51586486,45.39273529,37.14985366,28.47932432])/(2*np.pi)

WT_AS_1h_Rep1 = np.array([50.66175862,53.9987377,52.64864912,51.8772807,41.87719149,37.14536842,33.38675,28.1892973])/(2*np.pi)

WT_AS_3h_Rep1 = np.array([50.32694444,45.77857692,43.46612903,38.09658824,35.629,28.89985714,26.59467647,29.29032258])/(2*np.pi)

WT_AS_5h_Rep1 = np.array([32.10364706,37.11106452,44.62303333,43.67473077,37.33172222,31.09284211,25.1648125,19.81842857])/(2*np.pi)


Ninj1KO_0h_Rep1 = np.array([57.44104762,57.15961905,55.5749322,46.90422222,44.33847619,38.96306349,32.09495238,26.82925])/(2*np.pi)

Ninj1KO_1h_Rep1 = np.array([56.89017073,56.91923684,54.57254762,47.97167568,44.21253333,36.55536957,27.32914286,24.63145238])/(2*np.pi)


Ninj1KO_3h_Rep1 = np.array([47.09981818,46.82063636,41.9997931,37.8281875,36.43376667,35.58125,27.24725,26.32988462])/(2*np.pi)


Ninj1KO_5h_Rep1 = np.array([46.04660976,41.658,41.133,39.51008108,31.051,28.70419512,28.36660976,24.47951282])/(2*np.pi)


###### REP2 DATA

WT_AS_0h_Rep2 = np.array([62.56979487,63.34322581,57.89020455,50.06855556,49.03244737,44.11634146,38.34489286,32.50306667])/(2*np.pi)

WT_AS_1h_Rep2 = np.array([55.9376,53.18904651,50.98772727,49.82357143,46.57805714,41.23848649,35.79316129,29.44621429])/(2*np.pi)

WT_AS_3h_Rep2 = np.array([49.2809,49.30134375,46.6706,42.85973529,38.84193548,32.41630769,29.98358065,28.53333333])/(2*np.pi)

WT_AS_5h_Rep2 = np.array([35.22460784,38.29752632,46.16688889,42.53206667,37.12473684,32.58326923,28.30245455,25.15561111])/(2*np.pi)


Ninj1KO_0h_Rep2 = np.array([57.3728,57.98135897,52.02160526,47.19263158,43.16088095,35.83571429,32.40951515,27.56106061])/(2*np.pi)

Ninj1KO_1h_Rep2 = np.array([54.24211111,54.04735714,51.70531579,49.87682609,46.18152273,38.33753191,33.68288372,30.4404878])/(2*np.pi)


Ninj1KO_3h_Rep2 = np.array([44.58266667,43.50524324,40.99978947,38.67987179,36.97710526,35.25891667,30.606,25.73348571])/(2*np.pi)


Ninj1KO_5h_Rep2 = np.array([44.17554054,43.27360976,40.80115789,37.9446,36.50985,32.14204651,28.04230233,24.00314286])/(2*np.pi)



###### REP3 DATA

WT_AS_0h_Rep3 = np.array([ 54.1555493,50.83644776,47.01998485,42.66187324,39.74924138,34.86961111,31.06082927,26.18236667 ])/(2*np.pi)

WT_AS_1h_Rep3 = np.array([ 51.23006,51.40298113,45.66023256,42.23229412,37.07766667,33.55698148,32.74468571,27.61223077 ])/(2*np.pi)

WT_AS_3h_Rep3 = np.array([ 48.14540741,42.181775,41.87402222,38.41357692,34.91619048,30.15145455,28.73729167,22.0486 ])/(2*np.pi)

WT_AS_5h_Rep3 = np.array([ 36.75627273,38.40843182,41.3135,39.44829545,32.83959091,30.93409091,26.88858537,23.37366667])/(2*np.pi)

Ninj1KO_0h_Rep3 = np.array([55.93143333, 51.82896667, 46.20411765, 45.23607143, 39.37142424, 35.3995625, 28.38287097, 27.353])/(2*np.pi)

Ninj1KO_1h_Rep3 = np.array([52.170875,52.73282979,45.42325532,41.7776,38.47802632,34.8305122,30.81115625,28.01121053])/(2*np.pi)

Ninj1KO_3h_Rep3 = np.array([47.74954762,45.34678947,44.72879412,39.00403571,37.55925714,33.10918919,28.69912821,28.44705263])/(2*np.pi)

Ninj1KO_5h_Rep3 = np.array([45.96907895,42.14851282,42.48451282,39.27331429,32.61813158,30.97517949,29.23196667,23.27932143])/(2*np.pi)


data_Shock_Times= [
    (np.mean([WT_AS_0h_Rep1,WT_AS_0h_Rep2,WT_AS_0h_Rep3], axis=0), np.std([WT_AS_0h_Rep1,WT_AS_0h_Rep2,WT_AS_0h_Rep3], axis=0)),
        
        
    (np.mean([WT_AS_1h_Rep1,WT_AS_1h_Rep2,WT_AS_1h_Rep3], axis=0), np.std([WT_AS_1h_Rep1,WT_AS_1h_Rep2,WT_AS_1h_Rep3], axis=0)),
        
        
    (np.mean([WT_AS_3h_Rep1,WT_AS_3h_Rep2,WT_AS_3h_Rep3], axis=0), np.std([WT_AS_3h_Rep1,WT_AS_3h_Rep2,WT_AS_3h_Rep3], axis=0)),
        
        
    (np.mean([WT_AS_5h_Rep1,WT_AS_5h_Rep2,WT_AS_5h_Rep3], axis=0), np.std([WT_AS_5h_Rep1,WT_AS_5h_Rep2,WT_AS_5h_Rep3], axis=0)),
    
    
    (np.mean([Ninj1KO_0h_Rep1,Ninj1KO_0h_Rep2,Ninj1KO_0h_Rep3], axis=0), np.std([Ninj1KO_0h_Rep1,Ninj1KO_0h_Rep2,Ninj1KO_0h_Rep3], axis=0)),

    (np.mean([Ninj1KO_1h_Rep1,Ninj1KO_1h_Rep2,Ninj1KO_1h_Rep3], axis=0), np.std([Ninj1KO_1h_Rep1,Ninj1KO_1h_Rep2,Ninj1KO_1h_Rep3], axis=0)),
    
    (np.mean([Ninj1KO_3h_Rep1,Ninj1KO_3h_Rep2,Ninj1KO_3h_Rep3], axis=0), np.std([Ninj1KO_3h_Rep1,Ninj1KO_3h_Rep2,Ninj1KO_3h_Rep3], axis=0)),
    
    (np.mean([Ninj1KO_5h_Rep1,Ninj1KO_5h_Rep2,Ninj1KO_5h_Rep3], axis=0), np.std([Ninj1KO_5h_Rep1,Ninj1KO_5h_Rep2,Ninj1KO_5h_Rep3], axis=0)),
        
        ]
labels_Shock_Timesk  = ["WT+82 mOsm Shock 0H","WT+82 mOsm Shock 1H","WT+82 mOsm Shock 3H","WT+82 mOsm Shock 5H",
                        "$\Delta$Ninj1+82 mOsm Shock 0H","$\Delta$Ninj1+82 mOsm Shock 1H","$\Delta$Ninj1+82 mOsm Shock 3H","$\Delta$Ninj1+82 mOsm Shock 5H"]   
     
     

# Colors, markers, styles
colors = ["#FF03FF",'#0072B2', '#D55E00', '#009E73', '#CC79A7', '#56B4E9','#E69F00','indigo', '#F0E442', '#999999']
markers = ['o', 's', '^', 'D', 'v', '>', 'P', 'X']
line_styles = ['-', '--', '-.', ':', '-', '--', '-.', ':']




# Plot
fig, ax = plt.subplots(figsize=(6.5, 4.5))  # Slightly wider for 8 legends
for i in range(8):
    y, yerr = data_Shock_Times[i]
    
    
    ax.plot(time,y,line_styles[i],marker=markers[i],color=colors[i],label=labels_Shock_Timesk[i])

    ax.fill_between(time, y - yerr, 
                  y + yerr,
                 alpha=0.2, edgecolor=colors[i], facecolor=colors[i],linewidth=1)  

# Labels and title
# Hide specific spines
ax.spines[['right', 'top']].set_visible(False)
ax.set_ylim([3, 13])
plt.legend(loc='upper left',ncols=2,frameon=False)
plt.ylabel('Bleb Radius ($\mu$m)',fontsize=18)
plt.yticks(fontsize=16)
plt.xticks(fontsize=16)
plt.xlabel('Time (Hour)',fontsize=18)

plt.tight_layout()

# Save as high-res image
#plt.savefig('errorbar_8groups.png', dpi=600)
plt.savefig('BlebSizeTimesHypoShock.pdf',format='pdf', dpi=100)
plt.show()







fig, ax = plt.subplots(figsize=(6.5, 4.5))  # Slightly wider for 8 legends
for i in range(8):
    y, yerr = data_Shock_Times[i]
    
    
    ax.plot(data_Times[i],y,line_styles[i],marker=markers[i],color=colors[i],label=labels_Shock_Timesk[i])

    ax.fill_between(data_Times[i], y - yerr, 
                  y + yerr,
                 alpha=0.2, edgecolor=colors[i], facecolor=colors[i],linewidth=1)  

# Labels and title
# Hide specific spines
ax.spines[['right', 'top']].set_visible(False)
ax.set_ylim([3, 13])
plt.legend(loc='upper left',ncols=2,frameon=False)
plt.ylabel('Bleb Radius ($\mu$m)',fontsize=18)
plt.yticks(fontsize=16)
plt.xticks(fontsize=16)
plt.xlabel('Time (Hour)',fontsize=18)

plt.tight_layout()

# Save as high-res image
#plt.savefig('errorbar_8groups.png', dpi=600)
plt.savefig('BlebSizeTimesHypoShockRelative.pdf',format='pdf', dpi=100)
plt.show()











