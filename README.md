# Visualização de Orbitais Atômicos com Harmônicos Esféricos Reais

Este projeto consiste em um script em Python voltado para a modelagem computacional e visualização tridimensional da parte angular de orbitais atômicos para sistemas hidrogenoides. A aplicação resolve numericamente e plota os harmônicos esféricos reais a partir dos primeiros princípios da mecânica quântica, gerando superfícies interativas 3D que representam as geometrias espaciais clássicas (como os orbitais *s, p, d* e *f*).

Diferente de abordagens que utilizam pacotes prontos de química computacional, este programa implementa diretamente o algoritmo iterativo para o cálculo dos polinômios associados de Legendre e realiza de forma explícita as combinações lineares necessárias para transicionar dos harmônicos complexos para as funções de onda reais. O resultado é uma ferramenta matematicamente rigorosa e de alta utilidade didática para o estudo de estrutura atômica, simetria molecular e físico-química teórica.

---

## Fundamentação Teórica

Em mecânica quântica, as soluções da Equação de Schrödinger para sistemas hidrogenoides (átomos de um único elétron) revelam funções de onda que podem ser decompostas matematicamente por meio da separação de variáveis em uma componente radial e uma componente angular:

$$\psi(r, \theta, \phi) = R_{nl}(r) \cdot Y_l^m(\theta, \phi)$$

Esta versão do projeto foca exclusivamente na **função angular** $Y_l^m(\theta, \phi)$, que é a responsável por definir a simetria espacial e a orientação geométrica dos orbitais. Os harmônicos esféricos são normalizados analiticamente através da constante $K$:

$$K = \sqrt{\frac{(2l + 1)(l - |m|)!}{4\pi(l + |m|)!}}$$

Como os harmônicos esféricos puros contêm termos complexos ($e^{im\phi}$), eles não possuem representação geométrica direta no espaço cartesiano real. Para produzir as superfícies reais dos orbitais atômicos utilizados na descrição de ligações químicas, o código implementa as combinações lineares dos harmônicos complexos utilizando as variáveis angulares $\theta$ (colatitude) e $\phi$ (azimute):

* **Para $m > 0$:** Componente real proporcional a $\cos(m\phi)$
* **Para $m < 0$:** Componente real proporcional a $\sin(|m|\phi)$
* **Para $m = 0$:** Solução puramente zonal (independente de $\phi$)

---

## Relação dos Números Quânticos

O programa valida as entradas de acordo com as restrições físicas impostas pelas condições de contorno da equação diferencial:

| Número Quântico | Restrição | Significado Físico |
| --- | --- | --- |
| **Azimutal ($l$)** | $l \ge 0$ | Define o momento angular orbital do elétron (determina o tipo de orbital: s, p, d, f) |
| **Magnético ($m$)** | $-l \le m \le l$ | Define a orientação espacial do orbital em relação a um eixo de quantização z |

---

## Pré-requisitos e Execução

O projeto requer Python 3.10 ou superior e as bibliotecas NumPy e Matplotlib.

### 1. Instalação das dependências

```bash
pip install numpy matplotlib

```

### 2. Executando o script

No terminal, execute o arquivo principal:

```bash
python "Harmônicos_Esféricos.py"

```

O programa solicitará as entradas interativamente no terminal:

```text
Número quântico azimutal "l": 2
Número quântico magnético "m": 1

```

---

## Design da Visualização e Interpretação

O layout gráfico foi customizado para visualização acadêmica, eliminando ruídos visuais e mantendo o foco na física do problema:

* **Fase Positiva ($+$):** Azul sóbrio (#2F6F9F)
* **Fase Negativa ($-$):** Vermelho queimado (#B23A32)
* **Perspectiva:** Configurado com projeção ortográfica para preservar as proporções dos lobos angulares em qualquer ângulo de rotação, evitando distorções de ponto de fuga.

A distância da superfície desenhada até a origem (eixo central) é proporcional ao módulo da função angular, $|Y_l^m(\theta, \phi)|$. As cores indicam a alternância de fase matemática da função de onda, e não a presença de cargas elétricas líquidas. As regiões de transição onde as cores se cruzam representam os **nodos angulares**, planos ou cones onde a amplitude angular da função de onda é nula.

---

## Próximo Passo: Integração do Cálculo Radial

A evolução natural planejada para este repositório é a incorporação da **função de onda radial** $R_{nl}(r)$ para átomos hidrogenoides.

A implementação focará no desenvolvimento do algoritmo para os **Polinômios Associados de Laguerre**, introduzindo o número quântico principal ($n$). Com a união das componentes radial e angular, o projeto expandirá a plotagem da superfície qualitativa para o mapeamento tridimensional da **densidade de probabilidade total** ($|\psi|^2$), tornando possível visualizar tanto as cascas eletrônicas quanto a combinação de nodos radiais e angulares em um espaço contínuo.

---

## Referências Bibliográficas

* **LEVINE, Ira N.** *Quantum Chemistry*. 7th ed. Upper Saddle River: Pearson, 2014. (Capítulo dedicado ao momento angular e ao átomo de hidrogênio).
* **BALL, David W.** *Físico-Química*. Vol. 2. São Paulo: Cengage Learning, 2005. (Capítulo sobre mecânica quântica e a estrutura atômica).

---

## Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e compartilhar para fins acadêmicos e de estudo.
