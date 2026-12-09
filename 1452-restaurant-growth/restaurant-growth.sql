# Write your MySQL query statement below
with daily as
(select visited_on,sum(amount) as amount from Customer group by visited_on),

avgTable as ( select *, sum(amount) over (order by visited_on rows between 6 PRECEDING and CURRENT row) as total, row_number() over (order by visited_on) as RowNum from daily)

select visited_on,total as amount,round(total/7,2) as average_amount from avgTable 
where RowNum>=7 order by visited_on;
