# Varredor de Sites com Scrapy

Este projeto utiliza o framework Scrapy para realizar scraping de sites, coletando citações e informações de páginas como [Goodreads](https://www.goodreads.com/quotes) e [Quotes to Scrape](https://quotes.toscrape.com/).

## Estrutura

- `varredor_de_sites/spiders/`: Contém os spiders do projeto, como `goodreads.py`.
- `items.py`: Define os modelos de dados (ex: `CitacaoItem`).
- `scrapy.cfg`: Arquivo de configuração do projeto Scrapy.

## Como executar

1. **Instale as dependências**  
   Recomendado usar um ambiente virtual:
   ```sh
   pip install scrapy
   ```

2. **Execute um spider**  
   Na raiz do projeto (onde está o `scrapy.cfg`), rode:
   ```sh
   scrapy crawl quotebot -o resultados.csv
   ```
   Isso irá salvar os dados coletados em um arquivo CSV.

3. **Listar spiders disponíveis**
   ```sh
   scrapy list
   ```

## Exemplo de uso

O spider `quotebot` coleta citações do Goodreads, incluindo frase, autor e tags, navegando por múltiplas páginas automaticamente.

## Observações

- Os spiders podem ser adaptados para outros sites.
- Os dados podem ser exportados em outros formatos (`json`, `xml`, etc).

## Requisitos

- Python 3.7+
