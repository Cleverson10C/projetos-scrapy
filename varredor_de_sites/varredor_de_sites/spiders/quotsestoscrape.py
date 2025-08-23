<<<<<<< HEAD
import scrapy

# CamelCase
class QuotesToScrapeSpider(scrapy.Spider):
    # Identidade
    name = 'frasebot'
    # Request
    def start_requests(self):
        # Definir url(s) a varrer
        urls = ['https://www.quotes.toscrape.com/']

        for url in urls:
            yield scrapy.Request(url=url,callback=self.parse)    
    # Response
    def parse(self, response):
        # Salvar o conteudo da resposta em um arqivo HTML
        # with open('pag.html', 'wb') as arquivo:
        #     arquivo.write(response.body)
        try:
            link_proxima_pagina = response.xpath("//li[@class='next']/a/@href").get()
            if link_proxima_pagina is not None:
                proxima_pagina_url_completo = response.urljoin(link_proxima_pagina)
                yield scrapy.Request(url=proxima_pagina_url_completo, callback=self.parse)
        except:
            print('Chegamos na última página')
=======
import scrapy

# CamelCase
class QuotesToScrapeSpider(scrapy.Spider):
    # Identidade
    name = 'frasebot'
    # Request
    def start_requests(self):
        # Definir url(s) a varrer
        urls = ['https://www.quotes.toscrape.com/']

        for url in urls:
            yield scrapy.Request(url=url,callback=self.parse)    
    # Response
    def parse(self, response):
        # Salvar o conteudo da resposta em um arqivo HTML
        # with open('pag.html', 'wb') as arquivo:
        #     arquivo.write(response.body)
        try:
            link_proxima_pagina = response.xpath("//li[@class='next']/a/@href").get()
            if link_proxima_pagina is not None:
                proxima_pagina_url_completo = response.urljoin(link_proxima_pagina)
                yield scrapy.Request(url=proxima_pagina_url_completo, callback=self.parse)
        except:
            print('Chegamos na última página')
>>>>>>> 4529f67fbe0e19b2116f539b47b96ea81f77e985
