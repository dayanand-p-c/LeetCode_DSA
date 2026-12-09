# Write your MySQL query statement below
with cons as( select *,sum(weight) over (order by turn) as tot_weight from Queue)
select person_name from cons where tot_weight<=1000 order by turn desc limit 1;