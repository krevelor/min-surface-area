#################################################################
#
# Small program to answer a question posed to me by a friend
# She wanted to know the smallest surface area possible for a
# shape composed of n cubic cells, sticking to the grid and such.
# What I found is that it seems to be optimal to simply build out
# larger and larger cubes, layer by layer. I have no idea how to prove
# this, but after much fiddling I could not construct an example that beats this
#
# I created this program to help give a sense of how the surface area grows
# as n increases for my solution.
#
# Eden Carrier, 2025
#
# 



import matplotlib.pyplot as plt

# 'n' here is the dimension of the cube rather than the number of cells
maxn = 5

totals = []     # cumulative surface area
average = []    # running average; totals/count at each step
voxels = 1      # total number of cells
vs = [voxels]   # running count of cells; used as graph axis later
asymp = [6]     # list used to graph the function approached asymptotically

count = 6
totals.append(count)
average.append(count)

# helper function to increment all counts at once
# voxels alway increases
# count increases by val, which is usually zero
# all lists appended as appropriate
def inccount( val ):
    global count, voxels, totals, average, vs, asymp
    count += val
    voxels += 1
    totals.append( count )
    average.append( count/voxels )
    vs.append(voxels)
    asymp.append( 6 / (voxels**(1/3)) )

# snakes along creating each layer in such a way to delay adding
# surface area as long as possible
for n in range(1, maxn):
    # first face
    inccount(4)
    for m in range(1,n):
        inccount(2)
        for k in range(m-1):
            inccount(0)
        inccount(2)
        for k in range(m):
            inccount(0)
    #second face
    inccount(4)
    for m in range(1,n):
        inccount(2)
        for k in range(m-1):
            inccount(0)
        inccount(2)
        for k in range(m):
            inccount(0)
    inccount(2)
    for k in range(n-1):
        inccount(0)
    #third face
    inccount(4)
    for m in range(1,n+1):
        inccount(2)
        for k in range(m-1):
            inccount(0)
        inccount(2)
        for k in range(m):
            inccount(0)



plt.plot(vs, totals)
plt.show()
plt.plot(vs, average)
plt.plot(vs, asymp)
plt.show()
