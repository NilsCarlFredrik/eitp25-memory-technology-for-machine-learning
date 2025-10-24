# -*- coding: utf-8 -*-
"""
Created on Mon May 24 13:30:57 2021

@author: Nils
"""

from  scipy import *
from  pylab import *
from datahandling import *
from numpy import *
import time
import matplotlib.pyplot as plt


import math
import numpy as np
from matplotlib import cm





def plot_spikes(spike_array):
    
    spike_matrix = spike_array.reshape((int(math.sqrt(spike_array.shape[0])),\
                                int(math.sqrt(spike_array.shape[0]))))
    
    masked_matrix = np.ma.masked_where(spike_matrix == 0, spike_matrix)
    
    cmap = plt.cm.viridis
    cmap.set_bad(color='black')

    plt.figure(figsize=(5,4))
    
    im = plt.imshow(masked_matrix,vmin=0, vmax=max(spikes), cmap=cmap)
    plt.colorbar(im)
    plt.show()
    
    

def plotClassification(classification_array, title):
    rows = cols = int(sqrt(len(classification_array)))
    backgroundMatrix = zeros((rows,cols))
    classificationMatrix = zeros((rows,cols))
    startIndex = 0
    for r in range(0,rows):
        for c in range(0,cols):
            classificationMatrix [r,c] = classification_array[startIndex + c]
        startIndex = startIndex + cols
    
    fig, ax = plt.subplots()
    im = ax.imshow(backgroundMatrix)
    for r in range(0,rows):
        for c in range(0,cols):
           test = (classificationMatrix[r, c])
           text = ax.text(c, r, 1 if test == None else int(test), ha="center", va="center", color="w")
    plt.title(title)          
    plt.show()     


spikes = np.array(loadVariableFromDisk('Spikes'))

spike_matrix = spikes.reshape((int(math.sqrt(spikes.shape[0])),\
                                int(math.sqrt(spikes.shape[0]))))


finalLabels_1000_Classification = loadVariableFromDisk('finalLabels_1000_Classification')
plotClassification(finalLabels_1000_Classification,'Classification')