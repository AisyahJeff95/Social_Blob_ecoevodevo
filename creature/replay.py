import os
import pickle
from evaluation import eval_fitness
import matplotlib.pyplot as plt
import numpy as np
from pureples.shared.visualize import draw_net_3d
import glob
import creature.plot as plot

local_dir = os.path.dirname(__file__)
file_path=glob.glob(local_dir+"/*.pkl")[0]
with open(file_path, "rb") as f:
    Genomes = pickle.load(f)
genomes = Genomes[999]

best_ind=sorted([(g.fitness,ind) for ind,g in genomes])[-1][1]

eval_fitness(genomes,mode="GUI")

# plot.trajectory(60,genomes)
# plot.trajectory_2(60,genomes)
# plot.partsNum(Genomes)
plot.fitness(Genomes)
plt.show()