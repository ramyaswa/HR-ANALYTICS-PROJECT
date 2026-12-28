SHOW DATABASES;
USE hr_analytics;
select database();
select * from hr_cleaned limit 10;
select * from hr_cleaned;
select count(*) from hr_cleaned;
show tables;
select count(*) from hr_cleaned where Attrition = "yes";
select count(*) from hr_cleaned where attrition = "no" ;
select department ,count(*) as total_employees from hr_cleaned group by department;
select department ,count(*) as employees_left from hr_cleaned where attrition = "yes" group by department;

select department,round(sum(attrition='yes')*100.0/count(*),2)as attrition_rate from hr_cleaned group by department order by attrition_rate desc limit 1 ;
select age,count(*) as employees_left from hr_cleaned where attrition = 'yes'group by age order by age;

select overtime , attrition,count(*) as employee_count from hr_cleaned group by overtime,attrition;

select jobsatisfaction , attrition , count(*) as employee_count from hr_cleaned group by jobsatisfaction,attrition order by jobsatisfaction;

select case when age<25 then "below 25"
            when age  between 25 and 35 then "25-35"
            when age between 36 and 45 then "36-45"
            else "46 and above"
       end as age_group,attrition,count(*) as employee_count from hr_cleaned group by age_group,attrition order by age_group;
       
select jobrole,attrition,count(*)as employee_count from hr_cleaned group by jobrole,attrition order by jobrole;
SELECT JobRole,
ROUND(SUM(Attrition = 'Yes') * 100.0 / COUNT(*), 2) AS attrition_rate
FROM hr_cleaned
GROUP BY JobRole
ORDER BY attrition_rate DESC
LIMIT 1;