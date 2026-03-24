# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import sqlite3

class JobScraperPipeline:
    def open_spider(self, spider):
        self.conn = sqlite3.connect("jobs.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                title TEXT,
                company TEXT,
                location TEXT,
                link TEXT
            )
        """)

    def process_item(self, item, spider):
        self.cursor.execute("""
        INSERT INTO jobs VALUES (?,?,?,?)
        """, (
            item['title'],
            item['company'],
            item['location'],
            item['link']
        ))
        self.conn.commit()
        return item

    def close_spider(self, spider):
        self.conn.close()