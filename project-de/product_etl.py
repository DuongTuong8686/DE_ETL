import json
from sqlalchemy import create_engine,INTEGER,String,MetaData,Table,Column,DATETIME,ForeignKey,Float
from models import metadata,fact_orders,dim_product,dim_customer
with open('orders.json','r',encoding='utf-8') as f:
    data = json.load(f)
def transform(data):
    transformed_datas = []
    for order in data:
        for a in order['items']:
            transformed_data = {
                'product_id' : a['product_id'],
                'product_name' : a['product_name'],
                'price' : a['price'],
            }
            transformed_datas.append(transformed_data)
    return transformed_datas

engine = create_engine('sqlite:///order.db',echo=True)
metadata.create_all(engine)
def load(data):
    stmt=dim_product.insert().values(data)
    stmt=stmt.prefix_with("OR IGNORE")
    with engine.begin() as conn:
        conn.execute(stmt)

transform_data= transform(data)
load(transform_data)