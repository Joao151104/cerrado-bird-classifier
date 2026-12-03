# Cerrado Bird Classifier

Classificador de imagens que identifica 14 espécies de psitacídeos (araras, papagaios e periquitos) encontradas no Cerrado. Comparamos uma CNN treinada do zero com transfer learning a partir de uma ResNet-18 pré-treinada no ImageNet.

No conjunto de teste final, com imagens que o modelo não viu no treino, a ResNet-18 acertou **84%** das espécies, contra 66% da CNN própria.

Trabalho da disciplina *Tópicos Especiais em Matemática Aplicada* (UnB, 2025/2), feito por João Filipe de Oliveira Souza, Cayo Felipe Alencar Câmara e João Lucas Araújo Siqueira.

## Resultados

| Modelo | Entrada | Validação (melhor época) | Teste final (113 imagens) |
|---|---|---|---|
| BirdCNN (do zero) | 64×64 | 53,0% | 66,4% |
| ResNet-18 (transfer learning) | 224×224 | 71,1% | **84,1%** |

![Comparação de loss e acurácia no teste final](docs/comparacao-teste-final.png)

<details>
<summary>Curvas de treino</summary>

**BirdCNN**, 25 épocas:

![Curvas de treino da BirdCNN](docs/curvas-birdcnn.png)

**ResNet-18**, 20 épocas:

![Curvas de treino da ResNet-18](docs/curvas-resnet18.png)

</details>

## Dataset

São 2.879 imagens de treino em `dataset/Aves/`, uma pasta por espécie, e mais 113 imagens separadas em `dataset/Aves_teste_final/` para a avaliação final.

| Espécie | Nome popular | Imagens |
|---|---|---|
| *Anodorhynchus hyacinthinus* | Arara-azul-grande | 250 |
| *Amazona aestiva* | Papagaio-verdadeiro | 240 |
| *Ara ararauna* | Arara-canindé | 240 |
| *Psittacara leucophthalmus* | Periquitão | 222 |
| *Diopsittaca nobilis* | Maracanã-pequena | 217 |
| *Eupsittula aurea* | Periquito-rei | 216 |
| *Forpus xanthopterygius* | Tuim | 215 |
| *Ara chloropterus* | Arara-vermelha | 203 |
| *Primolius maracana* | Maracanã | 195 |
| *Amazona amazonica* | Curica | 189 |
| *Brotogeris chiriri* | Periquito-de-encontro-amarelo | 186 |
| *Orthopsittaca manilatus* | Maracanã-do-buriti | 184 |
| *Ara macao* | Araracanga | 172 |
| *Touit melanonotus* | Apuim-de-costas-pretas | 150 |

## Como funciona

**Pré-processamento.** Separamos 15% das imagens para validação, de forma estratificada. As imagens de treino passam por data augmentation (flip horizontal, rotação de até 10° e variação de brilho e contraste) e entram várias vezes no treino com transformações diferentes. As classes têm tamanhos diferentes, então usamos `WeightedRandomSampler` para que todas as espécies apareçam com a mesma frequência.

**BirdCNN.** Três blocos convolucionais (32, 64 e 128 filtros) com BatchNorm e MaxPool, seguidos de global average pooling e uma cabeça densa com dropout de 30%. Treinada com AdamW e cosine annealing.

**ResNet-18.** Pesos do ImageNet, com todas as camadas congeladas exceto `layer4`. A camada final foi trocada por uma cabeça `512 → 128 → 14` com dropout.

## O que aprendemos

- Com menos de 3 mil imagens, transfer learning foi muito melhor: a ResNet-18 passou a CNN própria em todas as épocas e chegou a 84% no teste.
- As duas redes sofreram overfitting. A ResNet-18 chega a 99% no treino, mas a validação fica perto de 70%. Mais dados e augmentation mais forte (recortes aleatórios, por exemplo) são os próximos passos naturais.
- Várias espécies são muito parecidas, como as maracanãs e os periquitos verdes, e é aí que a maior parte dos erros deve estar. Uma matriz de confusão ajudaria a confirmar isso.

## Como rodar

Precisa de Python 3.10 ou mais recente. O notebook usa CUDA ou a GPU do Mac (MPS) se houver, e cai para a CPU se não houver.

```bash
git clone https://github.com/Joao151104/cerrado-bird-classifier.git
cd cerrado-bird-classifier
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook cerrados_birds.ipynb
```

O `notify_email.py` é opcional: ele manda um e-mail quando o treino termina e lê as credenciais de variáveis de ambiente (veja o início do arquivo).

## Referências

- GOODFELLOW, I.; BENGIO, Y.; COURVILLE, A. *Deep Learning*. MIT Press, 2016.
- HE, K.; ZHANG, X.; REN, S.; SUN, J. *Deep Residual Learning for Image Recognition*. CVPR, 2016. [arXiv:1512.03385](https://arxiv.org/abs/1512.03385)
