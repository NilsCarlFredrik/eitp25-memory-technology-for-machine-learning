# -*- coding: utf-8 -*-
"""
Created on Thu May 20 13:37:59 2021

@author: Nils
"""

from datahandling import *

import math
import numpy as np

import matplotlib.pyplot as plt
from matplotlib import cm


spikes = np.array(loadVariableFromDisk('Spikes'))

spike_matrix = spikes.reshape((int(math.sqrt(spikes.shape[0])),\
                                int(math.sqrt(spikes.shape[0]))))


def plot_spikes(spike_array):
    
    # spike_matrix = spike_array.reshape((int(math.sqrt(spike_array.shape[0])),\
    #                             int(math.sqrt(spike_array.shape[0]))))
    
    # masked_matrix = np.ma.masked_where(spike_matrix == 0, spike_matrix)
    
    # cmap = plt.cm.viridis
    # cmap.set_bad(color='black')

    plt.figure(figsize=(5,4))
    fig, ax = plt.subplots()
    # im = plt.imshow(masked_matrix,vmin=0, vmax=max(spikes), cmap=cmap)
    im = plt.imshow(spike_matrix)
    # plt.colorbar(im)
    plt.show()


plot_spikes(spikes)



# soft_lat_spikes = np.array([9.0, 6.0, 9.0, 7.0, 11.0, 8.0, 10.0, 7.0, 11.0, 11.0, 10.0, 7.0, 10.0, 7.0, 10.0, 5.0, 9.0, 9.0, 11.0, 6.0, 11.0, 6.0, 12.0, 9.0, 10.0, 10.0, 7.0, 9.0, 8.0, 11.0, 6.0, 9.0, 8.0, 5.0, 11.0, 7.0, 6.0, 7.0, 11.0, 10.0, 7.0, 7.0, 8.0, 7.0, 8.0, 10.0, 8.0, 11.0, 6.0, 7.0, 5.0, 10.0, 12.0, 9.0, 8.0, 9.0, 8.0, 6.0, 7.0, 5.0, 11.0, 7.0, 6.0, 9.0, 10.0, 8.0, 7.0, 5.0, 5.0, 7.0, 7.0, 11.0, 7.0, 11.0, 7.0, 6.0, 10.0, 5.0, 7.0, 8.0, 8.0, 6.0, 6.0, 10.0, 6.0, 5.0, 11.0, 8.0, 11.0, 10.0, 7.0, 5.0, 7.0, 10.0, 12.0, 7.0, 6.0, 10.0, 12.0, 6.0, 6.0, 7.0, 6.0, 6.0, 8.0, 14.0, 11.0, 7.0, 12.0, 8.0, 12.0, 6.0, 11.0, 10.0, 11.0, 7.0, 11.0, 10.0, 11.0, 8.0, 11.0, 11.0, 10.0, 11.0, 8.0, 12.0, 6.0, 9.0, 7.0, 5.0, 10.0, 7.0, 11.0, 6.0, 12.0, 8.0, 5.0, 11.0, 11.0, 6.0, 8.0, 6.0, 10.0, 10.0, 11.0, 9.0, 7.0, 5.0, 9.0, 5.0, 6.0, 7.0, 10.0, 5.0, 11.0, 10.0, 9.0, 10.0, 10.0, 7.0, 8.0, 11.0, 12.0, 9.0, 10.0, 10.0, 6.0, 8.0, 6.0, 9.0, 7.0, 10.0, 6.0, 11.0, 7.0, 11.0, 7.0, 6.0, 6.0, 6.0, 11.0, 7.0, 7.0, 10.0, 10.0, 8.0, 6.0, 11.0, 8.0, 8.0, 9.0, 7.0, 12.0, 7.0, 12.0, 8.0])

# plot_spikes(soft_lat_spikes)

# small_soft_spikes = np.array([13.0, 12.0, 11.0, 11.0, 13.0, 9.0, 10.0, 9.0, 12.0, 10.0, 11.0, 12.0, 12.0, 10.0, 9.0, 12.0, 9.0, 12.0, 12.0, 12.0, 11.0, 10.0, 12.0, 10.0, 10.0])

# plot_spikes(small_soft_spikes)
