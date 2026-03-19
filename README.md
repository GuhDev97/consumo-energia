# ⚡ Calculadora de Consumo Elétrico Inteligente

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)
![Licença](https://img.shields.io/badge/Licença-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

> Uma ferramenta simples e interativa para estimar o consumo de energia elétrica de aparelhos domésticos. Desenvolvido como parte de um programa de iniciação em tecnologia.

## 🎯 Objetivo

Ajudar os usuários a entenderem melhor o gasto energético de seus aparelhos, promovendo o uso consciente de energia. O programa calcula o consumo mensal em kWh e estima o custo em reais com base em uma tarifa fixa.

## ⚙️ Como Funciona?

O programa solicita três informações simples:
1.  **Nome do aparelho** (ex: Geladeira, Chuveiro, TV).
2.  **Potência do aparelho** em Watts (geralmente informada no manual ou etiqueta do produto).
3.  **Tempo de uso diário** em horas.

Em seguida, aplica a seguinte fórmula para o cálculo:

**`Consumo Mensal (kWh) = (Potência (W) * Horas por dia * 30 dias) / 1000`**

O resultado é exibido de forma clara, incluindo uma estimativa de custo (considerando R$ 0,75 por kWh).

## 🛠️ Tecnologias Utilizadas

*   ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) **Python 3.x** - Lógica do programa.
*   ![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=flat&logo=visual-studio-code&logoColor=white) **VS Code** - Editor de código.
*   ![Git](https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white) **Git** - Controle de versão.
*   ![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white) **GitHub** - Plataforma para publicação do código.

## 🚀 Como Executar o Projeto

Siga os passos abaixo para rodar a calculadora no seu computador:

### Pré-requisitos
*   Ter o **Python 3** instalado. [Baixe aqui](https://www.python.org/downloads/)
*   Ter um terminal (Prompt de Comando, PowerShell ou similar).

### Passo a Passo

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/GuhDev97/consumo-energia.git