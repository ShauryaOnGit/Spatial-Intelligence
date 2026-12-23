import numpy as np
import matplotlib.pyplot as plt

r_o = np.array([[-1, 1, 5], [-1, -1, 5], [1, -1, 5], [1, 1, 5], [-1, 1, 7], [1, 1, 7], [1, -1, 7], [-1, -1, 7]])
r_o_shifted = r_o + np.array([0, 0, -3])
edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 7), (2, 6), (3, 5),
]
f = 10

fig, ax = plt.subplots()

def project(r_o, f):
    r_o = np.asarray(r_o, dtype=float)
    r_i = []
    if r_o.ndim == 2 and r_o.shape[1] == 3:
    #.shape makes sure that each datapoint has x y and z coordinates (ie 3 bits of information).
    # .ndim makes sure the entire dataset can be written in the form of a table with rows and columns.
        for i in range(len(r_o)):
            z_o = r_o[i][2]
            if z_o > 0:
                r_i.append([f * (r_o[i][0]/z_o), f * (r_o[i][1]/z_o)])
            else:
                r_i.append([np.nan, np.nan])
        r_i = np.array(r_i, dtype=float)
        return r_i
    else:
        raise ValueError("Expected r_o to have shape (N, 3)")

r_i = project(r_o_shifted, f)

for a, b in edges:
    x_coords = [r_i[a, 0], r_i[b, 0]]
    y_coords = [r_i[a, 1], r_i[b, 1]]
    if np.any(np.isnan(x_coords)) or np.any(np.isnan(y_coords)):
        continue
    ax.plot(x_coords, y_coords, color='red')

ax.set_aspect("equal", adjustable='box')

plt.show()






