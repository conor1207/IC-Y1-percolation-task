from collections import deque
import matplotlib.pyplot as plt
import random
import numpy as np
def prob_calculator(dimensions, neigbourconditions, wrapped, itr: int = 50, probability: float = 0.5):
    dic = {}
    activesitelist = []
    dim = dimensions
    percolation_num = 0
    for i in range(0, (itr)):
        lattice1 = Nodes(dim, dic, activesitelist)
        x, y = lattice1.workout_lattice_locations()
        lattice1.latticestructure = lattice1.assign_nodes_as_active_or_not(y, x, probability)
        #lattice1.plot_nodes(show=False)
        if lattice1.find_percolation_path(neigbourconditions, wrapped):
            percolation_num = percolation_num +1 
    
    print(percolation_num)
    print(f"itr is:  {itr}")

    return (percolation_num/itr)

class Nodes:
    def __init__(self, dimensions, latticestructure: dict, activesitelist: list):
        self.dimensions = dimensions
        self.latticestructure = latticestructure
        self.activesitelist = activesitelist

    def workout_lattice_locations(self):
        xcoords = list(range(self.dimensions+1))
        ycoords = list(range(self.dimensions+1))
        return xcoords, ycoords
    
    def assign_nodes_as_active_or_not(self, ycoords, xcoords, probability: float = 0.5):
        assignedsites = {}
        for i in xcoords:
            assignedsites[i] = {}
            for j in ycoords:
                assignedsites[i][j] = "active" if random.random() < probability else "blocked"
        return assignedsites
    
    def plot_nodes(self, show=True):
        self.activesitelist.clear()
        xs_a, ys_a, xs_b, ys_b = [], [], [], []
        for xcoord, row in self.latticestructure.items():
            for ycoord, state in row.items():
                if state == "active":
                    xs_a.append(xcoord); ys_a.append(ycoord)
                    self.activesitelist.append((xcoord, ycoord))
                else:
                    xs_b.append(xcoord); ys_b.append(ycoord)
        plt.figure(figsize=(6,6))
        plt.scatter(xs_b, ys_b, c='blue', s=25, label='blocked')
        plt.scatter(xs_a, ys_a, c='red', s=25, label='active')
        plt.legend(loc='upper right')
        plt.title('Lattice')
        plt.xlim(-0.5, self.dimensions+0.5)
        plt.ylim(-0.5, self.dimensions+0.5)
        plt.gca().set_aspect('equal', adjustable='box')
        plt.grid(True, linestyle=':', linewidth=0.5)
        if show:
            plt.show()
        return self.activesitelist

    def get_neighbours(self, x, y, neigbourconditions=1, wrapped=False):
        if neigbourconditions == 1:
            neighbours = [(x, y-1), (x, y+1), (x-1, y), (x+1, y)]
        elif neigbourconditions == 2:
            neighbours = [
                (x-1, y-1), (x, y-1), (x+1, y-1),
                (x-1, y),               (x+1, y),
                (x-1, y+1), (x, y+1), (x+1, y+1)
            ]
        else:
            raise ValueError("neigbours must be 1st or 2nd")

        xmax = self.dimensions
        ymax = self.dimensions
        wrapped_neighbours = []

        for nx, ny in neighbours:
    
            if wrapped:
                if nx < 0:
                    nx = xmax
                elif nx > xmax:
                    nx = 0
           
            if 0 <= ny <= ymax:
                if 0 <= nx <= xmax:
                    wrapped_neighbours.append((nx, ny))

        return wrapped_neighbours

    def find_percolation_path(self, neigbourconditions = 1, wrapped=False):
        visited = set()
        parent = {}
        queue = deque()

        for x in range(self.dimensions+1):
            if self.latticestructure[x][self.dimensions] == "active":
                coord = (x, self.dimensions)
                queue.append(coord)
                visited.add(coord)
                parent[coord] = None

        target = None
        while queue:
            cx, cy = queue.popleft()

            if cy == 0:
                target = (cx, cy)
                break

            for nx, ny in self.get_neighbours(cx, cy, neigbourconditions = 1, wrapped=wrapped):
                if (nx, ny) not in visited and self.latticestructure[nx][ny] == "active":
                    visited.add((nx, ny))
                    parent[(nx, ny)] = (cx, cy)
                    queue.append((nx, ny))
        if target is None:
            print("No percolation path found.")
            
            return False

       
        path = []
        cur = target
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()

        print(f"Percolation path length: {len(path)}")


        return True


print(f"probability of percolation on a wrapped lattice with second neigbours = {prob_calculator(50,2,True, 20, 0.5)}")
print(f"probability of percolation on a wrapped lattice with first neigbours = {prob_calculator(50,1,True, 20, 0.5)}")
print(f"probability of percolation on a non wrapped lattice with second neigbours = {prob_calculator(50,2,False, 20, 0.5)}")
print(f"probability of percolation on a non wrapped lattice with first neigbours = {prob_calculator(50,1,False, 20, 0.5)}")

j = 0
xarray = []
yarray_wrap_second = []
yarray_wrap_first = []
yarray_first = []
yarray_second = []

while j <= 1:
    xarray.append(j)
    yarray_wrap_second.append(prob_calculator(50,2,True,100, j))
    yarray_wrap_first.append(prob_calculator(50,1,True,100, j))
    yarray_second.append(prob_calculator(50,2,False,100, j))
    yarray_first.append(prob_calculator(50,1,False,100, j))
    j = j + 0.05


fig, axs = plt.subplots(2, 2)
axs[0, 0].plot(xarray, yarray_wrap_second, 'tab:blue')
axs[0, 0].set_title("Wrapped with Second Neighbours")
axs[0, 1].plot(xarray, yarray_wrap_first, 'tab:orange')
axs[0, 1].set_title("Wrapped with first neighbours")
axs[1, 0].plot(xarray, yarray_first, 'tab:green')
axs[1, 0].set_title("Non wrapped with first neighbours")
axs[1, 1].plot(xarray, yarray_second, 'tab:red')
axs[1, 1].set_title("Non wrapped with second neighbours")

for ax in axs.flat:
    ax.set(xlabel="Prob of site activation", ylabel="Prob of percolation path")

for ax in axs.flat:
    ax.label_outer()



plt.show()

array_rep_025 = []
array_rep_06 = []
N_stat = 50
L = 10
var06 = []
var025 = []
L_array = []
while L <= 100:
    for i in range(0, N_stat):
        array_rep_06.append(prob_calculator(L, 2, True, 20, 0.6))
        array_rep_025.append(prob_calculator(L, 2, True, 20, 0.25))
    L_array.append(L)
    var025.append(np.var(array_rep_025))
    var06.append(np.var(array_rep_06))
    L = L + 10

fig, (ax1, ax2) = plt.subplots(1, 2)
fig.suptitle('Variance against L for p = 0.25 and p = 0.6')
ax1.plot(L_array, var025)
ax2.plot(L_array, var06)
plt.show()

dic = {}
activesite = []

lattice2 = Nodes(25, dic, activesite)
x, y = lattice2.workout_lattice_locations()
lattice2.latticestructure = lattice2.assign_nodes_as_active_or_not(y, x, probability=0.55)
lattice2.plot_nodes(show=True)



