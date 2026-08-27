#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jan  7 16:35:24 2026

@author: davidgomez
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 27 16:26:22 2025

@author: davidgomez
"""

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
from scipy.stats import ttest_ind  
import subprocess
from scipy import stats

from statsmodels.stats import oneway

%matplotlib inline


#Treatments_Avg = np.array([0.399388889,0.639595623,0.388466667,0.642551852,0.4377,0.633611111,0.445972222,0.613733333])

#Treatments_Std = np.array([0.044052473,0.077238216,0.028847415,0.042884758,0.042271622,0.017619507,0.037146139,0.025136892])

control = [0.436,0.411666667,0.3505]

AS = [0.7011,0.664777778,0.552909091]

EGTA = [0.38,0.4206,0.3648]

Batpta = [0.6311,0.69,0.606555556]

Jasp = [0.4592,0.4649,0.389]

Lat = [0.620333333,0.6536,0.6269]

Hypo = [0.461,0.403666667,0.47325]

LatHypo = [0.6425,0.596,0.6027]


Treatments_Avg = [np.mean(control),np.mean(Hypo),np.mean(Jasp),np.mean(AS),np.mean(Lat),np.mean(LatHypo)]

Treatments_Std =  [np.std(control),np.std(Hypo),np.std(Jasp),np.std(AS),np.std(Lat),np.std(LatHypo)]



#categories = ['Control','AS','EGTA','Bapta','Jasplakinolide','Latrunculin B','Hypo Shock','Lat + hypo']


categories = ['Control','Hypo Shock','Jasplakinolide', 'AS','Lat B','Lat B + Hypo']

# Colors, markers, styles
colors = ["#FF03FF", "#2A9D8E",'#0072B2', '#009E73', '#CC79A7', '#E69F00', '#56B4E9', '#F0E442', '#999999']
markers = ['o', 's', '^', 'D', 'v', '>', 'P', 'X']
line_styles = ['-', '--', '-.', ':', '-', '--', '-.', ':']




# Create the bar plot with error bars
fig, ax = plt.subplots(figsize=(5.5, 5.5)) 


ax.errorbar(categories, Treatments_Avg, yerr=Treatments_Std, fmt='o', markersize=8, color="#FF03FF", ecolor='k', elinewidth=2.5, capsize=10, capthick=3)
ax.set_ylim([0.3, 0.9])
ax.spines[['right', 'top']].set_visible(False)
plt.ylabel('Contour CV',fontsize=16)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)
ax.set_xticklabels(categories, minor=False, rotation=30,fontsize=13)

plt.tight_layout()
plt.savefig('CVmCherry.pdf',format='pdf', dpi=10000)
plt.show()



print(ttest_ind(control, Hypo,equal_var=False))

print(ttest_ind(control, Jasp,equal_var=False))


print(ttest_ind(control, AS,equal_var=False))
print(ttest_ind(control, Lat,equal_var=False))
print(ttest_ind(control, LatHypo,equal_var=False))










########3 CONTROL DMSO




EGTA = [0.432142857,0.387,0.3878 ]

Batpta = [0.407714286,0.4095,0.392]

Jasp = [0.466142857,0.369,0.3506]

Lat = [0.411571429,0.4155,0.376]

Hypo = [0.409,0.38,0.386833333]

LatHypo = [0.3815,0.437666667,0.411857143]


Treatments_Avg_Cont = [np.mean(Hypo),np.mean(Jasp),np.mean(Lat),np.mean(LatHypo)]

Treatments_Std_Cont =  [np.std(Hypo),np.std(Jasp),np.std(Lat),np.std(LatHypo)]


categories_Control = ['Hypo Shock','Jasplakinolide','Lat B','Lat B + Hypo']

fig, ax = plt.subplots(figsize=(5.5, 5.5)) 


ax.errorbar(categories_Control, Treatments_Avg_Cont, yerr=Treatments_Std_Cont, fmt='o', markersize=8, color="#FF03FF", ecolor='k', elinewidth=2.5, capsize=10, capthick=3)
ax.set_ylim([0.3, 0.7])
ax.spines[['right', 'top']].set_visible(False)
plt.ylabel('Contour CV',fontsize=16)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)
ax.set_xticklabels(categories_Control, minor=False, rotation=30,fontsize=13)

plt.tight_layout()
plt.savefig('CVmCherryControl.pdf',format='pdf', dpi=100)
plt.show()



print(ttest_ind(Hypo, Jasp,equal_var=False))

print(ttest_ind(Hypo, Lat,equal_var=False))

print(ttest_ind(Hypo, LatHypo,equal_var=False))





