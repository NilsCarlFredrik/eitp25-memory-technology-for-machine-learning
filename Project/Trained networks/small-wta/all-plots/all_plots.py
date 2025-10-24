# -*- coding: utf-8 -*-
"""
Created on Mon May 24 14:52:35 2021

@author: Nils
"""


from datahandling import *

import math
import numpy as np
from  scipy import *
from  pylab import *
import time
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.ticker import PercentFormatter

plt.rcParams['figure.dpi'] = 300

################# NAME NETWORK HERE #########################
network_name = '5 x 5'
#############################################################


def plot_accuracy_hist(accuracy_array, global_accuracy):
    data = accuracy_array*100
    positions = np.arange(10)
    labels = tuple('0123456789')
    bar_width = 0.8 
    plt.bar(positions, data, bar_width, bottom=None)
    plt.xticks(positions, labels)
    plt.title('Accuracy of ' + network_name + ' Network')
    plt.figtext(0.5, 0.01, \#'\n Max: ' + str(max(data)) + '   Min: ' + str(min(data)) \
                #+ '   Standard deviation: ' + str(round(std(data), 2) + "\n Global accuracy: " \
                 str(round(100*global_accuracy,2)) + "%", ha="center", fontsize=12)
    plt.gca().yaxis.set_major_formatter(PercentFormatter())
    plt.show()
    
def plot_output_neurons_hist(classification_array):
    mod_classification = ["None" if v is None else int(v) for v in classification_array]
    unique, counts = np.unique(mod_classification, return_counts=True)
    class_dict = dict(zip(unique, counts))
    
    data = np.array(list((class_dict.values())))
    positions = np.arange(data.size)
    labels = tuple(class_dict.keys())
    bar_width = 0.8 
    barlist = plt.bar(positions, data, bar_width, bottom=None)
    if 'None' in labels: barlist[-1].set_color((0.75,0,0))
    plt.xticks(positions, labels)
    plt.title('Number of Output Neurons per Digit for \n' + network_name + ' Network')
    plt.figtext(0.5, 0.01, 'Max: ' + str(max(data)) + '   Min: ' + str(min(data)) \
                + '   Standard deviation: ' + str(round(std(spikes), 2)), ha="center", fontsize=12)
    plt.show()
    if 'None' in labels: nr_of_neurons = str(class_dict["None"]) 
    else: nr_of_neurons = '0'
    print("\n Number of output neurons that didn't spike: " + nr_of_neurons)
    return
    
def plot_spikes_hist(spike_array, classification_array):
    spikes_per_digit = dict.fromkeys(list('0123456789'), 0)
    spikes_per_digit['None'] = 0
    mod_classification = ["None" if v is None else str(int(v)) for v in classification_array]
    for i in range(spike_array.size):
        spikes_per_digit[mod_classification[i]] += int(spike_array[i])
    # print(spikes_per_digit)
    del spikes_per_digit['None']
    data = np.array(list((spikes_per_digit.values())))
    positions = np.arange(data.size)
    labels = tuple(spikes_per_digit.keys())
    bar_width = 0.8 
    plt.bar(positions, data, bar_width, bottom=None)
    plt.xticks(positions, labels)
    plt.title('Number of Spikes per Digit for \n' + network_name + ' Network')
    plt.figtext(0.5, 0.01, 'Max: ' + str(max(data)) + '   Min: ' + str(min(data)) \
                + '   Standard deviation: ' + str(round(std(spikes), 2)), ha="center", fontsize=12)
    plt.show()
    return


def createMatrices(spike_array, classification_array, rows, cols):
    spikeMatrix = zeros((rows,cols))
    classificationMatrix = zeros((rows,cols))
    startIndex = 0
    for r in range(0,rows):
        for c in range(0,cols):
            spikeMatrix[r,c] = spike_array[startIndex+c]
            classificationMatrix [r,c] = classification_array[startIndex + c]
        startIndex = startIndex + cols
        
        spikeMatrix = np.ma.masked_where(spikeMatrix == 0, spikeMatrix) # Add mask for neurons that didn't spike
        
    return spikeMatrix, classificationMatrix    

def plotSpikesAndClassification(spike_array, classification_array):
    rows = cols = int(sqrt(len(classification_array)))
    classification_array = [10 if v is None else v for v in classification_array] #handle None type objects
    spikeMatrix, classificationMatrix = createMatrices(spike_array, classification_array, rows, cols)
    cmap = plt.cm.viridis
    cmap.set_bad(color='black')
    fig, ax = plt.subplots()
    im = ax.imshow(spikeMatrix)
    for r in range(0,rows):
        for c in range(0,cols):
           #fig, ax = plt.subplots()
           #im = ax.imshow(spikeMatrix)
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
        
    return 

        


accuracy = np.array(loadVariableFromDisk('AccuracyArray'))
global_accuracy = loadVariableFromDisk('GlobalAccuracy')
spikes =  np.array(loadVariableFromDisk('Spikes'))
classification = np.array(loadVariableFromDisk('finalLabels_1000_Classification'))

plot_accuracy_hist(accuracy, global_accuracy)
plot_output_neurons_hist(classification)
plot_spikes_hist(spikes, classification)
plotSpikesAndClassification(spikes,classification)




