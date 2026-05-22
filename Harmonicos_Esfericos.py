import numpy as np
from math import factorial
import plotly.graph_objects as go

# Algoritmo de Legendre com proteção numérica para os polos
def polinomio_legendre(l, m, x):
    pmm = 1.0
    if m > 0:
        sign = 1.0 if m % 2 == 0 else -1.0
        # Garante que a base nunca seja negativa devido a arredondamentos em x = ±1
        base = max(0.0, 1.0 - x * x)
        pmm = sign * pow(factorial(2 * m - 1) * base, (m / 2))
    if l == m:
        return pmm
    pmm1 = x * (2 * m + 1) * pmm
    if l == m + 1:
        return pmm1
    for n in range(m + 2, l + 1):
        pmn = (x * (2 * n - 1) * pmm1 - (n + m - 1) * pmm) / (n - m)
        pmm = pmm1
        pmm1 = pmn
    return pmm1

# Entrada de dados
l = int(input('Número quântico azimutal "l": '))
m = int(input('Número quântico magnético "m": '))

# Constante de normalização
K = np.sqrt(((2 * l + 1) * factorial(l - abs(m))) / (4 * np.pi * factorial(l + abs(m))))

# Gerando a malha angular de forma densa 
phi = np.linspace(0, 2 * np.pi, 120)
tht = np.linspace(0, np.pi, 60)
Phi, Tht = np.meshgrid(phi, tht)

# Vetorizando o cálculo de Legendre sobre a matriz inteira
v_legendre = np.vectorize(lambda x: polinomio_legendre(l, abs(m), x))
P_lm = v_legendre(np.cos(Tht))

# Cálculo do Harmônico Esférico Real (Y) vetorizado
if m > 0:
    Y = np.sqrt(2) * K * np.cos(m * Phi) * P_lm
elif m < 0:
    Y = np.sqrt(2) * K * np.sin(abs(m) * Phi) * P_lm
else:
    Y = K * P_lm

# Coordenadas esféricas para cartesianas usando o raio r = abs(Y)
R = np.abs(Y)
X = R * np.sin(Tht) * np.cos(Phi)
Y_c = R * np.sin(Tht) * np.sin(Phi)
Z = R * np.cos(Tht)

# Definição de cores baseadas no sinal da fase (Y)
intensidade = np.where(Y >= 0, 1.0, -1.0)

# Construindo o gráfico interativo com Plotly (WebGL)
fig = go.Figure(data=[go.Surface(
    x=X, y=Y_c, z=Z,
    surfacecolor=intensidade,
    colorscale=[[0, '#B23A32'], [0.5, '#B23A32'], [0.5, '#2F6F9F'], [1, '#2F6F9F']],
    showscale=False,
    cmin=-1, cmax=1,
    lighting=dict(ambient=0.6, diffuse=0.8, roughness=0.9, specular=0.2),
    hoverinfo='none'
)])

# Ajustes estéticos e de proporção de eixos (aspecto 1:1:1)
limite = float(np.max(np.abs([X, Y_c, Z])) * 1.18)
config_eixo = dict(
    showbackground=False,
    showgrid=True,
    gridcolor='#D3D7DB',
    zeroline=True,
    zerolinecolor='#2F3437',
    zerolinewidth=2,
    showline=True,
    linecolor='#2F3437',
    tickfont=dict(size=10, color='#374151'),
    range=[-limite, limite]
)

fig.update_layout(
    title=f'Orbital Atômico: l = {l}, m = {m}',
    scene=dict(
        xaxis=dict(config_eixo, title=dict(text='x', font=dict(size=13, color='#1F2933'))),
        yaxis=dict(config_eixo, title=dict(text='y', font=dict(size=13, color='#1F2933'))),
        zaxis=dict(config_eixo, title=dict(text='z', font=dict(size=13, color='#1F2933'))),
        aspectmode='cube',
        camera=dict(eye=dict(x=1.45, y=1.45, z=1.05))
    ),
    margin=dict(l=0, r=0, b=0, t=60),
    paper_bgcolor='white',
    plot_bgcolor='white'
)

fig.show()