import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

I = np.array([
    [0, 0, 1, 1],
    [1, 2, 2, 2],
    [3, 3, 3, 4],
    [4, 5, 6, 7]
])

plt.imshow(I, cmap='gray', vmin=0, vmax=7)
plt.axis('off')
plt.savefig('image_originale.png', bbox_inches='tight')
