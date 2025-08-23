<<<<<<< HEAD
# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy
from itemloaders.processors import MapCompose, TakeFirst, Join

def tirar_espacos_em_branco(valor):
    return valor.strip()
    
def processar_caracteres_especiais(valor):
    return valor.replace('\n', '').replace('\r', '')

class CitacaoItem(scrapy.Item):
    frases = scrapy.Field(
        input_processor=MapCompose(tirar_espacos_em_branco,processar_caracteres_especiais),
        output_processor=TakeFirst()
    )    
    autor = scrapy.Field(
        input_processor=MapCompose(
            tirar_espacos_em_branco,processar_caracteres_especiais),
        output_processor=TakeFirst()
    )
    tags = scrapy.Field(
       aoutput_processor=Join(','),
    )
 

=======
# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class VarredorDeSitesItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    pass
>>>>>>> 4529f67fbe0e19b2116f539b47b96ea81f77e985
