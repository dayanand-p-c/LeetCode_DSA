# Write your MySQL query statement below
select round(avg(case when d.order_date=d.customer_pref_delivery_date then 1.0 else 0.0 end)*100,2) as immediate_percentage 
from Delivery d where d.order_date=(select min(d2.order_date) 
from Delivery d2 where d2.customer_id=d.customer_id);