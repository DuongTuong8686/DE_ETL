import json
from sqlalchemy import create_engine,INTEGER,String,MetaData,Table,Column,DATETIME,ForeignKey,Float
from models import metadata,fact_orders,dim_product,dim_customer
with open('orders.json','r',encoding='utf-8') as f:
    data = json.load(f)
def transform(data):
    transformed_datas = []
    i=0
    for order in data:
        for a in order['items']:
            i+=1
            transformed_data = {
                    'order_item_id': i,
                    'order_id' : order['order_id'],
                    'customer_id' : order['customer']['id'],
                    'product_id' : a['product_id'],
                    'quantity' : a['quantity'],
                    'unit_price' : a['price'],
                    'total_price' : a['quantity'] * a['price'],
                    'order_date' : order['order_date'],
                }
            transformed_datas.append(transformed_data)
    return transformed_datas

engine = create_engine('sqlite:///order.db',echo=True)
metadata.create_all(engine)
def load(data):
    stmt=fact_orders.insert().values(data)
    stmt=stmt.prefix_with("OR IGNORE")
    with engine.begin() as conn:
        conn.execute(stmt)

transform_data= transform(data)
load(transform_data)


                
        
        