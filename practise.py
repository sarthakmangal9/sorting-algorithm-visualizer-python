import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random

data = [random.randint(1, 100) for _ in range(20)]

fig, ax = plt.subplots()

bars = ax.bar(range(len(data)), data, align='edge')

ax.set_xlim(0, len(data))
ax.set_ylim(0, 110)

iterations = [0]

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

            iterations[0] += 1
            yield arr

def update(arr, bars):
    for bar, val in zip(bars, arr):
        bar.set_height(val)

ani = animation.FuncAnimation(
    fig,
    update,
    fargs=(bars,),
    frames=bubble_sort(data),
    interval=100,
    repeat=False
)

plt.show()