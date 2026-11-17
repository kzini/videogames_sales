![Python](https://img.shields.io/badge/Python-3.10-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.2-green)
[![Deploy](https://img.shields.io/badge/🚀_Streamlit-Live-success)](https://gen7-videogames-sales.streamlit.app/)
![API](https://img.shields.io/badge/API-IGDB-orange)

# Análise de vendas da 7ª geração de videogames

Dashboard interativo de análise comparativa de vendas de jogos da sétima geração de consoles: **Xbox 360**, **PlayStation 3** e **Nintendo Wii**.

A análise investiga como diferenças nos padrões de consumo regionais e estratégias das empresas se refletem no desempenho comercial das plataformas ao longo da geração.

---

##  Acesse o Dashboard

**[Clique aqui para abrir o app](https://gen7-videogames-sales.streamlit.app/)**

---

## Estrutura do Projeto

```
videogames_sales/
│
├── src/
│   ├── analytics.py          # Funções utilitárias de cálculo (percentuais, agregações)
│   ├── constants.py          # Configurações: regiões, consoles, cores e fontes
│   ├── data_cleaning.py      # Pipeline de deduplicação, imputação e correção manual
│   ├── igdb_api.py           # Integração com API IGDB para imputação de dados de ano de lançamento
│   └── visualization.py      # Funções customizadas de plot com Matplotlib
│
├── notebooks/
│   ├── data_cleaning.ipynb   # ETL completo: limpeza, transformação e preparação dos dados
│   └── videogames_sales.ipynb
│
├── data/
│   ├── vg_clean_data.csv     # Dataset limpo e processado (saída do ETL)
│   └── Video_Games.csv       # Dataset original bruto (VGChartz)
│
├── app.py                    # Aplicação Streamlit (dashboard interativo)
├── requirements.txt
└── README.md
```

---

## Pipeline de dados

### 1. Coleta
- **Fonte**: Dataset público  do VGChartz.
- **Foco**: Filtragem para 7ª geração (Playstation 3, Xbox 360, Wii).

### 2. Tratamento de duplicatas (`data_cleaning.py`)
- Remoção de duplicatas exatas por plataforma;
- Resolução de títulos homônimos (*Need for Speed: Most Wanted* 2005 vs. 2012);
- Agregação de registros fragmentados por região.

### 3. Imputação de dados faltantes
- **Ano de lançamento**: Busca automatizada via **API IGDB** para complementar 70 títulos ausentes. A consulta é realizada pelo título do jogo, retornando até 3 resultados. O código seleciona o primeiro resultado com `first_release_date` válido entre 2005 e 2016, sem validação adicional de edição ou plataforma. Para 10 títulos não identificados pela busca automatizada, foi realizado preenchimento manual.

- **Publisher**: 5 valores nulos preenchidos manualmente com referências oficiais.
- **Classificação etária**: Valores ausentes mantidos sem imputação, considerando as diferenças entre os sistemas de classificação ESRB (América do Norte) e CERO (Japão).

### 4. Correções manuais

| Jogo | Campo | Valor original | Valor corrigido |
|---|---|---|---|
| *Kinect Adventures!* | Plataforma | Wii | X360 |
| *FIFA Soccer 13* | Gênero | Action | Sports |

- **critic_score**: Normalização dos valores para a escala de 0 a 10.

### 5. Exportação
- Dataset final exportado para `data/vg_clean_data.csv` e consumido pelo dashboard Streamlit.

---

## Limitações dos dados

Os dados de vendas utilizados neste projeto são estimativas da VGChartz referentes ao mercado de mídia física e não contemplam integralmente as vendas digitais.

Além disso, por se tratarem de estimativas, os valores podem diferir dos números efetivos de vendas.

Essa limitação deve ser considerada na interpretação dos resultados, especialmente nas comparações entre regiões e plataformas. Como a distribuição digital ganhou relevância ao longo da geração, a ausência dessas vendas pode tornar as estimativas menos representativas do desempenho comercial total dos jogos, sobretudo nos anos finais do período analisado.

Portanto, as análises representam padrões observados nas estimativas de vendas físicas disponíveis na base, não necessariamente o desempenho comercial total dos jogos.

---

## Funcionalidades do dashboard

O app Streamlit oferece 4 abas interativas com filtros dinâmicos de região e plataforma:

| Aba | Conteúdo |
|-----|----------|
| **Visão Geral** | Market share global (pie chart), participação por plataforma/região e evolução temporal de lançamentos |
| **Jogos** | Top 10 vendas por plataforma, top 10 exclusivos por plataforma e top 10 títulos por gênero selecionado |
| **Gêneros** | Market share por gênero, top gêneros por plataforma e distribuição de títulos por gênero e plataforma|
| **Publishers** | Top 10 publishers por região e portfólio de gêneros das 15 maiores publishers |

---

## Como executar localmente

### 1. Clone o repositório
```bash
git clone https://github.com/kzini/videogames_sales.git
cd videogames_sales
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Execute o app Streamlit
```bash
streamlit run app.py
```

---

## Deploy

O dashboard está disponível em:

**[Abrir app](https://gen7-videogames-sales.streamlit.app/)**
---

## Principais Insights

### Mercado norte-americano
- Predomínio de **shooters, esportes e ação**;
- Forte presença de publishers ocidentais (EA, Activision, Microsoft);
- **Xbox 360** lidera consistentemente em vendas regionais.

### Mercado japonês
- Alta concentração de **JRPGs** e títulos de publishers japonesas (Square Enix, Capcom, Nintendo);
- Melhor desempenho relativo do **PlayStation 3** e **Wii**;
- Baixa penetração do **Xbox 360**, mesmo em títulos multiplataforma.

### Mercado europeu
- Maior equilíbrio entre plataformas com vantagem para o **PlayStation 3**;
- Preferência mais similar ao mercado norte-americano.

### Performance por plataforma
- **Xbox 360**: Hegemonia na América do Norte, foco em público hardcore, relevância marginal no Japão;
- **PlayStation 3**: Desempenho mais equilibrado globalmente; vantagem no Japão sustentada por títulos exclusivos e JRPGs;
- **Nintendo Wii**: Sucesso global impulsionado por exclusivos first-party (*Wii Sports*, *Mario Kart Wii*) e apelo casual/familiar.

### Diferenças Intragênero
Mesmo em gêneros populares entre as regiões, observam-se diferenças. Indicando que preferências culturais influenciam não apenas o gênero consumido. Por exemplo, no gênero *sports*, há forte demanda do público norte-americano por esportes locais como *NFL* e *NBA*. Já os públicos japonês e europeu demonstram preferência por futebol. Sendo que os japoneses preferem a franquia *Pro Evolution Soccer* da publisher japonesa *Konami*, já os europeus, *FIFA* da *EA*.

---

> **Nota:** Todas as colunas de vendas (`na_sales`, `jp_sales`, etc.) estão em **milhões de unidades vendidas**.

## Autor

**Bruno Casini**  
LinkedIn: https://www.linkedin.com/in/kzini  
GitHub: https://github.com/kzini
