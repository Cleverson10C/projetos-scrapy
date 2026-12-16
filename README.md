# 🕷️ Coleta de Dados com Scrapy

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scrapy](https://img.shields.io/badge/Scrapy-406B42?style=for-the-badge&logo=scrapy&logoColor=white)

## 📋 Sobre o projeto

Este projeto utiliza o framework Scrapy para coletar dados de sites como Goodreads e Quotes to Scrape, extraindo citações, autores e tags.

## 🗂️ Estrutura do projeto

- `spiders/` — Contém os spiders (robôs de coleta) como `goodreads.py` e `proxynet.py`.
- `items.py` — Define os modelos de dados para os itens coletados.
- `scrapy.cfg` — Arquivo de configuração do Scrapy.

## 🚀 Como executar

1. Instale o Scrapy:
   ```sh
   pip install scrapy
   ```

2. Execute um spider:
   ```sh
   scrapy crawl quotebot -o resultados.csv
   ```
   O arquivo `resultados.csv` será gerado com os dados coletados.

3. Para listar os spiders disponíveis:
   ```sh
   scrapy list
   ```

## 📦 Requisitos

- Python 3.7 ou superior
- Scrapy

## 📌 Observações

- Os spiders podem ser adaptados para outros sites.
- Os dados podem ser exportados em formatos como CSV, JSON, XML, etc.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
