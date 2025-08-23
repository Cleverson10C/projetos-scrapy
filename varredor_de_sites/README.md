# Varredor de Sites com Scrapy

Este projeto utiliza o framework Scrapy para coletar dados de sites como Goodreads e Quotes to Scrape, extraindo citações, autores e tags.

## Estrutura do Projeto

- `spiders/` — Contém os spiders (robôs de coleta) como `goodreads.py` e `proxynet.py`.
- `items.py` — Define os modelos de dados para os itens coletados.
- `scrapy.cfg` — Arquivo de configuração do Scrapy.

## Como usar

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

## Requisitos

- Python 3.7 ou superior
- Scrapy

## Observações

- Os spiders podem ser adaptados para outros sites.
- Os dados podem ser exportados em formatos como CSV, JSON, XML, etc.