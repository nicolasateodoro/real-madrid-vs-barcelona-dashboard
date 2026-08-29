# ⚽ Real Madrid vs FC Barcelona — Dashboard

### 📊 Análise Comparativa de Dados Esportivos

Este projeto é um **dashboard interativo desenvolvido em Python** para analisar e comparar o desempenho do **Real Madrid** e do **FC Barcelona** durante as temporadas **2014/15 a 2017/18**.

A aplicação transforma dados esportivos em **indicadores, gráficos e análises interativas**, permitindo explorar diferentes aspectos do desempenho dos dois clubes ao longo do período.

---

## 🖼️ Dashboard

![Dashboard](dashboard.png)

---

## 🎯 Objetivo do Projeto

O objetivo deste projeto é demonstrar como a **análise de dados e a visualização de informações** podem ser utilizadas para transformar grandes conjuntos de dados esportivos em informações mais fáceis de interpretar.

A aplicação permite comparar os dois clubes através de diferentes métricas e competições, facilitando a identificação de tendências e diferenças de desempenho.

---

## 📌 O que é possível analisar?

O dashboard permite explorar:

* ⚽ Gols marcados
* 🥅 Gols sofridos
* 📈 Saldo de gols
* 🏆 Títulos conquistados
* ✅ Vitórias
* 🤝 Empates
* ❌ Derrotas
* 📊 Aproveitamento
* 🎯 Gols por jogo
* 🧤 Jogos sem sofrer gols
* 🟨 Cartões amarelos
* 🟥 Cartões vermelhos
* 🏟️ Desempenho na La Liga
* 🔥 Confrontos de El Clásico

Essas estatísticas estão disponíveis através de filtros e diferentes visualizações no dashboard.

---

## 🏆 Competições

Os dados podem ser analisados considerando diferentes competições:

* 🇪🇸 La Liga
* 🏆 Copa del Rey
* 🌍 UEFA Champions League
* 🇪🇸 Supercopa da Espanha
* 📊 Todas as competições

O dashboard permite selecionar a competição desejada através da barra lateral.

---

## 🔥 Modo El Clásico

O projeto também possui um modo específico para analisar os **confrontos diretos entre Real Madrid e Barcelona**.

Nessa seção é possível visualizar:

* Número de El Clásicos disputados
* Vitórias
* Gols marcados
* Gols sofridos
* Evolução dos confrontos por temporada

Também são apresentados gráficos específicos para vitórias e gols marcados nos confrontos diretos.

---

## 📊 Visualizações

O dashboard utiliza diferentes tipos de gráficos para facilitar a interpretação dos dados:

### 📊 Gráfico de barras

Utilizado para comparar o desempenho dos clubes em cada temporada.

### 📈 Gráfico de linhas

Utilizado para visualizar a evolução das estatísticas ao longo dos anos.

### 🥧 Gráfico de proporção

Permite observar a participação de cada clube no total da estatística selecionada.

### 🏆 Títulos por temporada

Apresenta a quantidade de títulos conquistados por cada clube em cada temporada.

### 🏟️ Análise da La Liga

Mostra a posição final e os pontos conquistados pelos clubes na competição.

---

## 🛠️ Tecnologias utilizadas

* 🐍 **Python**
* 🐼 **Pandas**
* 📊 **Plotly**
* 🎈 **Streamlit**
* 📗 **Excel**

O Pandas é utilizado para carregar e manipular os dados, enquanto Plotly e Streamlit são utilizados para criar as visualizações e a interface interativa.

---

## 📁 Estrutura do Projeto

```text
dashboard-real-madrid-barcelona/
│
├── dashboard.png
├── .gitignore
├── app.py
├── README.md
├── Real_Madrid_Barcelona_2014_2018_Dados_Verificaveis.xlsx
└── requirements.txt
```

### 📄 Principais arquivos

**`app.py`**
Código principal responsável pelo funcionamento do dashboard.

**`Real_Madrid_Barcelona_2014_2018_Dados_Verificaveis.xlsx`**
Arquivo contendo os dados utilizados pela aplicação.

**`requirements.txt`**
Lista das bibliotecas necessárias para executar o projeto.

**`dashboard.png`**
Imagem de demonstração da interface do dashboard.

**`.gitignore`**
Define arquivos e pastas que não devem ser enviados ao repositório.

---

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone URL_DO_SEU_REPOSITORIO
```

### 2. Entre na pasta

```bash
cd dashboard-real-madrid-barcelona
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute o dashboard

```bash
python -m streamlit run app.py
```

Depois de executar o comando, o Streamlit iniciará a aplicação e disponibilizará o dashboard no navegador.

---

## 👀 Quer ver o dashboard funcionando?

Se você quiser explorar o projeto **na prática**, basta clonar o repositório, instalar as dependências e executar:

```bash
python -m streamlit run app.py
```

⚽ **Abra no navegador e explore os dados, filtros e comparações entre Real Madrid e FC Barcelona.**

---

## 📚 Fontes dos dados

Os dados utilizados no projeto são apresentados no próprio dashboard como provenientes de:

* FBref
* UEFA
* StatMuse
* oGol

Essas fontes são identificadas na aplicação como referências dos dados utilizados.

---

## 👨‍💻 Autor

**Nicolas Teodoro**

Linkedin: www.linkedin.com/in/nícolas-teodoro

Github: https://github.com/nicolasateodoro

Projeto desenvolvido como parte do meu portfólio de **Python, análise de dados e visualização de informações**.

