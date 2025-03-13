# Define the number of rows (height of the triangle)
n = 5


for i in range(n, 0, -1):

# start: The value where the range starts. In this case, it starts from n.

# stop: The value where the range stops (but does not include). Here, it is 0. So the loop will stop before reaching 0.

# step: The step or increment/decrement between each iteration. In this case, it is -1, which means that the loop will decrement by 1 on each iteration.
  

    for j in range(i):
        print('*', end=' ')
    print()  
