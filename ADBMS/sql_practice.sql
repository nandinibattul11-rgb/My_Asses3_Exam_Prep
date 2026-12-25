create database Hospital_Management;

use Hospital_Management;

create table doctor(d_id int not null primary key,
dname varchar(50),specialization varchar(50),experience int,
salary float);

create table patient(p_id int not null primary key,pname 
varchar(50),age int, gender varchar(10),d_id int, 
Foreign key (d_id) references doctor(d_id));

insert into doctor values(101,'Rahul','Cardiology',10,25000),
(102,'Priya','Neurology',12,30000),
(103,'Sneha','Dentist',6,15000),
(104,'Maliha','Nurology',2,10000),
(105,'Sneha','Orthopedics',4,28000);

insert into patient values(1,'Divya',43,'F',101),
(2,'Drishti',36,'F',102),
(3,'Varun',45,'M',101),
(4,'Bob',44,'M',103),
(5,'Naira',39,'F',104),
(6,'Kamla',41,'F',105),
(7,'Abhi',38,'M',103);

update doctor set dname = "Riya" where d_id = 105;
-- Display all patients whose age is greater than 40--
select * from patient where age > 40;

-- List doctors whose specialization is either Cardiology or Neurology.
select dname,specialization from doctor where
 specialization = "Cardiology" or "Neurology";
 
 -- Display doctors having experience between 5 and 15 years.
 select dname,experience from doctor where experience 
 between 5 and 15;
 
 -- Find the total number of patients assigned to each doctor.
 select d.dname,count(p.p_id) from doctor d  join patient p 
 on d.d_id = p.d_id group by d.d_id,d.dname;
 
 -- Calculate the average salary of all doctors.
 select dname,avg(salary) as avg_salary from doctor
 group by dname;
 
 -- Find the highest salary among all doctors.
 select max(salary) from doctor;
 
 -- Display the doctor who has the second-highest salary.
 select max(salary) from doctor where salary < 
 (select max(salary) from doctor);
 
-- Update the specialization of doctor named 'Rahul' to 'Orthopedics'.
update doctor set specialization = "Orthopedics" 
where dname = "Rahul";

select * from doctor where dname = "Rahul";

-- Add a column email to the Patient table and apply a UNIQUE constraint.
alter table patient add column email varchar(30) unique;
show tables
show create table patient

-- Apply a RIGHT JOIN on Patient and Doctor tables and display the patient names and doctor names
select d.dname ,p.pname from patient p right join doctor d
on d.d_id = p.d_id;

-- Online Shopping
create database Online_shopping;
use Online_shopping;

create table product(p_id int not null primary key,pname
varchar(50),category varchar(50),price float,stock int);

create table customer(c_id int not null primary key,
cname varchar(50),city varchar(50),age int,p_id int,
foreign key(p_id) references product(p_id));

INSERT INTO product VALUES
(101, 'Laptop', 'Electronics', 55000, 15),
(102, 'Mobile', 'Electronics', 25000, 30),
(103, 'Shoes', 'Fashion', 2000, 50),
(104, 'Watch', 'Accessories', 1500, 20),
(105, 'Headphones', 'Electronics', 3000, 40);

INSERT INTO customer VALUES
(1, 'Rahul', 'Pune', 24, 101),
(2, 'Priya', 'Mumbai', 22, 102),
(3, 'Amit', 'Nashik', 28, 103),
(4, 'Sneha', 'Pune', 25, 104),
(5, 'Rohan', 'Mumbai', 30, 101),
(6, 'Naira', 'Satara', 31,103);

SELECT * FROM customer;

SELECT * FROM product;

-- Display all products having a price greater than 1000.
select * from product where price > 2000;

-- Find customers belonging to Pune city.
select * from customer where city = "Pune";

-- Display products whose stock is between 10 and 50.
select pname,stock from product where stock between 10 and 50;

-- Count the number of products in each category.
select category,count(p_id) as no_of_products from 
product group by category;

-- Find the total price of all products.
select sum(price) as Total_Price from product;
select pname,sum(price) as Total_Price from product group by pname;

-- 6. Find the maximum and minimum product prices.
select min(price) from product;
select max(price) from product;

-- 7. Display products having a price greater than the average 
-- product price
select * from product where price > 
(select avg(price) from product);

-- Update the stock of 'Laptop' to 25.
update product set stock = 25 where pname = 'Laptop';

/* Add a column discount to Product
 and apply a CHECK constraint (discount >= 0). */
 alter table product add column discount int
 check(discount >=0);
 
 show create table product;
 
 -- Apply an INNER JOIN on Customer 
 -- and Product to display customer names and product names.
 select c.cname ,p.pname from customer c inner join 
 product p on c.p_id = p.p_id;







