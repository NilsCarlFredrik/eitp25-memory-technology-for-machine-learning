# -*- coding: utf-8 -*-
"""
Created on Thu May 13 19:12:06 2021
@author: fajer
"""
from  scipy import *
from  pylab import *
from datahandling import *
from numpy import *
import time
import matplotlib.pyplot as plt

def createMatrices(spike_array, classification_array, rows, cols):
    spikeMatrix = zeros((rows,cols))
    classificationMatrix = zeros((rows,cols))
    startIndex = 0
    for r in range(0,rows):
        for c in range(0,cols):
            spikeMatrix[r,c] = spike_array[startIndex+c]
            classificationMatrix [r,c] = classification_array[startIndex + c]
        startIndex = startIndex + cols
        
        #
        spikeMatrix = np.ma.masked_where(spikeMatrix == 0, spikeMatrix)
        #
        
    return spikeMatrix, classificationMatrix    

def plotSpikesAndClassification(spike_array, classification_array):
    rows = cols = int(sqrt(len(classification_array)))
    spikeMatrix, classificationMatrix = createMatrices(spike_array, classification_array, rows, cols)
    cmap = plt.cm.viridis
    cmap.set_bad(color='black')
    fig, ax = plt.subplots()
    im = ax.imshow(spikeMatrix)
    for r in range(0,rows):
        for c in range(0,cols):
           # fig, ax = plt.subplots()
           # im = ax.imshow(spikeMatrix)
           textColor = "w"
           if spikeMatrix[r,c] > 14:
               textColor = "black"
           if classificationMatrix[r, c] == 10:
               text = ax.text(c, r, 'X',
                       ha="center", va="center", color=textColor)
           else:
               text = ax.text(c, r, int(classificationMatrix[r, c]),
                       ha="center", va="center", color=textColor, fontsize = 50/math.sqrt(len(spikes))+6)
           
    plt.colorbar(im)
    plt.title('Number of spikes & Classification \n ' + network_name + ' Network')          
    plt.show()
        
    return classificationMatrix

# def plotClassification(classification_array, title):
#     rows = cols = int(sqrt(len(classification_array)))
#     backgroundMatrix = zeros((rows,cols))
#     classificationMatrix = zeros((rows,cols))
#     startIndex = 0
#     for r in range(0,rows):
#         for c in range(0,cols):
#             classificationMatrix [r,c] = classification_array[startIndex + c]
#         startIndex = startIndex + cols
    
#     fig, ax = plt.subplots()
#     im = ax.imshow(backgroundMatrix)
#     for r in range(0,rows):
#         for c in range(0,cols):
#            # temp = '-' if classificationMatrix[r, c] == None else str(int(classificationMatrix[r, c])
#            if classificationMatrix[r, c] == 10:
#                text = ax.text(c, r, 'X',
#                ha="center", va="center", color="w")
#            else:
#                text = ax.text(c, r, str(int(classificationMatrix[r, c])),
#                ha="center", va="center", color="w")
               
#     plt.title(title)          
#     plt.show()  


network_name = 'Fixed Threshold'
        
n = loadVariableFromDisk('nbrOfCorrectArray')
t = loadVariableFromDisk('testerCounter')
count = loadVariableFromDisk('nbrOfTimesPresented')
accuracyArray = loadVariableFromDisk('AccuracyArray')
spikes = loadVariableFromDisk('Spikes')
GlobalAccuracy = loadVariableFromDisk('GlobalAccuracy')
finalLabels_1000_Classification = loadVariableFromDisk('finalLabels_1000_Classification')
finalLabels_1000_Classification = [10 if v is None else v for v in finalLabels_1000_Classification]

cMatrix = plotSpikesAndClassification(spikes,finalLabels_1000_Classification)
# plotClassification(finalLabels_1000_Classification,'Classification')