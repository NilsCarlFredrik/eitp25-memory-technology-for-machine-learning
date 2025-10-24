# -*- coding: utf-8 -*-
"""
Created on Fri May 21 18:42:43 2021
@author: fajer
"""
from  scipy import *
from  pylab import *
from datahandling import *
from numpy import *
import time
import matplotlib.pyplot as plt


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
           text = ax.text(c, r, int(classificationMatrix[r, c]),
                       ha="center", va="center", color="w")
    plt.title(title)          
    plt.show() 
    

finalLabels_1000_Classification = loadVariableFromDisk('finalLabels_1000_Classification')
plotClassification(finalLabels_1000_Classification,'Classification')