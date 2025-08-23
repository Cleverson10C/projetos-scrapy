<<<<<<< HEAD
# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class VarredorDeSitesPipeline:
    def process_item(self, item, spider):
        return item
=======
# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class VarredorDeSitesPipeline:
    def process_item(self, item, spider):
        return item
>>>>>>> 4529f67fbe0e19b2116f539b47b96ea81f77e985
