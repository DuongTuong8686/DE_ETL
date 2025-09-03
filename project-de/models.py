from sqlalchemy import create_engine,INTEGER,String,MetaData,Table,Column,DATETIME,ForeignKey,Float
metadata = MetaData()
fact_orders = Table('fact_orders',metadata,
               Column('order_item_id',INTEGER,primary_key=True),
               Column('order_id',String),
               Column('customer_id',String,ForeignKey('dim_customer.customer_id')),
               Column('product_id',String,ForeignKey('dim_product.product_id')),
               Column('quantity',INTEGER),
               Column('unit_price',Float),
               Column('total_price',Float),
               Column('order_date',String)
              )
dim_product = Table('dim_product',metadata,
        
            
               Column('product_id',String,primary_key=True),
                Column('product_name',String),
                Column('price',Float)
              )

dim_customer = Table('dim_customer',metadata,
        
            
               Column('customer_id',String,primary_key=True),
                Column('name',String),
                Column('email',String)
              )
