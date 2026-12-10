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

n = I.size
L = 8

nk = np.bincount(I.flatten())

hn = nk / n

hc = hn.cumsum()

sk = np.round(hc * (L - 1)).astype(int)

S = sk[I]

nk_eq = np.bincount(S.flatten())

# plot
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].bar(range(L), nk)
ax[0].set_title("Histogramme original")

ax[1].bar(range(L), nk_eq)
ax[1].set_title("Histogramme égalisée")

plt.tight_layout()
plt.savefig("histogrammes.png", bbox_inches="tight")
plt.close()

# génération d'image originale et égalisée aprés la transformation
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].imshow(I, cmap='gray', vmin=0, vmax=L-1)
ax[0].set_title('Image originale')
ax[0].axis('off')

ax[1].imshow(S, cmap='gray', vmin=0, vmax=L-1)
ax[1].set_title('Image égalisée')
ax[1].axis('off')

plt.savefig("comparaison_images.png", bbox_inches="tight")
plt.close()

# le contraste et la brillance
c_i = (I.max() - I.min()) / (I.max() + I.min())
c_s = (S.max() - S.min()) / (S.max() + S.min())

b_i = I.mean()
b_s = S.mean()

print(f"Contraste : originale = {c_i}, égalisée = {c_s}")
print(f"Brillance : originale = {b_i}, égalisée = {b_s}, écart = {abs(b_i - b_s)}")

# l'étirement
fig, ax = plt.subplots(1, 3, figsize=(10, 4))

s_etirement = (L - 1) / (I.max() - I.min()) * (I - I.min())
s_etirement = np.round(s_etirement).astype(int)
nk_etirement = np.bincount(s_etirement.flatten(), minlength=L)

ax[0].bar(range(L), nk)
ax[0].set_title("Histogramme original")

ax[1].bar(range(L), nk_etirement)
ax[1].set_title("Histogramme avec étirement")

ax[2].bar(range(L), nk_eq)
ax[2].set_title("Histogramme égalisée")

plt.tight_layout()
plt.savefig("histogrammes_etirement_egalisation.png", bbox_inches="tight")
plt.close()


# les courbes de transformation de l'étirement et l'égalisation
r = np.arange(L)

s_lin = (L - 1) / (I.max() - I.min()) * (r - I.min())

fig, ax = plt.subplots(figsize=(5, 5))

ax.plot(r, s_lin, 'o-', label="Étirement")
ax.step(r, sk, where='post', label="Égalisation")
ax.plot(r, sk, 'o')

ax.set_xlabel("niveau original $r_k$")
ax.set_ylabel("nouveau niveau $s_k$")

ax.set_xticks(r)
ax.set_yticks(r)

ax.grid(alpha=0.3)

ax.legend()

plt.savefig("courbes_transformation.png", bbox_inches="tight")
plt.close()