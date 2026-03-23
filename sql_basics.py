"""
Many apps allow you to interact with stored data, such as usernames, passwords, or friends lists
We'll now learn SQL, a language that helps us work with databases. SQL is a programming language we use to select, modify, and insert data in databases.
Most databases are collections of tables storing different pieces of data. Tables are like spreadsheets, storing information about a specific kind of data,
such as this table storing users' names and usernames.

In many databases, each entry has a unique ID called a primary key to help identify records easily.

Each row of a table represents a new item. The first row contains data about a user item's ID 1, name John Doe, and username @johndoe
Each column of a table represents a specific attribute of the data, such as id, name, or username. These columns define the type of information stored for each item in the table
"""

print("Selecting Data")
"""
We'll use the following table of users to work with
userID	name	            email                       age
1	    Tony Stark	        ironman@avengers.com        23
2	    Bruce Wayne	        batman@gotham.com           34
3	    Leia Organa	        princess@rebellion.org      24
4	    Hermione Granger	hermione@hogwarts.edu       18
5	    Frodo Baggins	    frodo@shire.me              45

We code SELECT to retrieve data from a database.
We code SELECT, followed by the name of the column we want to pick. Let's pick the column called name to select the names' of our users.
Finally, we need to define the table we want to query by coding FROM followed by the table's name (end an SQL statement with a semicolon):
    SELECT name FROM users; - we get a list of names!
In python:
    cursor.execute('SELECT name FROM Users')
    users = cursor.fetchall()
    for user in users:
        print(user)
When requesting data with SQL statements like SELECT, we say that we're making a query.
SQL keywords (like SELECT, FROM, WHERE, INSERT, UPDATE, JOIN, GROUP BY) are written in UPPERCASE.
Table names, column names, schemas, aliases — your custom names — are written in lowercase or camelCase.

With SQL, we can also select multiple columns in one query.
When selecting multiple columns, we use commas, to separate column names, like here with name, email.
Select values from both the name and email columns by coding:
    SELECT name, email FROM users;
In python:
    cursor.execute('SELECT username, age FROM Users WHERE age > ?', (49,))
    users = cursor.fetchall()
    for user in users:
        print(user)
To select all columns of a table like stock, we'd have to code all of their names.
To make things easier, we can select all columns of a table using the select all symbol * instead.
    SELECT * FROM Users;

When selecting a column that has duplicate values like country here, we get all the values, including duplicates.
We can use DISTINCT to only select unique values, removing any duplicates from the results of our query:
    SELECT DISTINCT name FROM users;
"""
print("Ordering Data")
"""
Understanding data is easier when the items are ordered, like patients ordered by their name:
    SELECT * FROM Users ORDER BY name;
    
Ordering by text properties like name is different than ordering by numeric properties.
Ordering by a column with text values like name arranges the items in alphabetical order, based on the first letter of their name
When ordering by numerical values, like age, items are arranged in numerical order, based on their age values
We can order items ascending starting with the smallest value, or descending
    ORDER BY orders items ascending by default, which is the same as adding the ASC keyword at the end
        SELECT * FROM Users ORDER BY name ASC;
    ORDER BY DESC orders items in descending order
        SELECT * FROM Users ORDER BY name DESC;
"""
print("Filtering Data")
"""
Often, we'll want to filter for items that satisfy a condition, like only Users of a certain age
We use WHERE to only select items that fulfill a condition, like having the value on the major column
    SELECT * FROM Users WHERE age = 20;             ->  if numeric values 
    SELECT * FROM Users WHERE name = 'Tony Stark';  ->  if text values 

When using conditions, we don't have to select all columns with *. We can select only a couple, like name and age
    SELECT name, age FROM Users WHERE age = 45;   
We can also skip on selecting the column we put a condition on: 
    SELECT name, email FROM Users WHERE age = 45;

in python - option one but -> ПЛОХО - уязвимо для SQL-инъекций:
cursor.execute('SELECT * FROM Users WHERE age = 45')    
users = cursor.fetchall()
for user in users:
    print(user)

in python - version with parameterization - best practice -> ХОРОШО - защищено от инъекций:
cursor.execute('SELECT name, age FROM Users WHERE age = ? AND email = ?', (45, frodo@shire.me))
users = cursor.fetchall()
for user in users:
    print(user)
"""
print("Using the Inequality Operators")
"""
Sometimes we want to select data that doesn't satisfy a condition, like all students that are not in their first year
To check if a column's value is not equal to another, we use the inequality operator <>:
    SELECT * FROM Users WHERE age <> 45;     -> not equal to 1
    SELECT * FROM Users WHERE age <> 'Tony Stark';

Sometimes, comparisons with = or <> are not flexible enough.
We can use conditions to select items having a property less or more or less and equal and more and equal than a value
    SELECT * FROM Users WHERE age < 20;
    SELECT * FROM Users WHERE age <= 20;
    SELECT * FROM Users WHERE age > 20;
    SELECT * FROM Users WHERE age >= 20;
"""
print("Aliasing")
"""
Table or column names can get quite long, like first_name and last_name here
To simplify names like first_name or to give columns a different meaning within a query, we use aliasing
By giving a column an alias, we assign them a temporary name aliasing doesn't change the name in the original table.
When aliasing, we start by selecting the column as usual. Then, we use AS with an alias, like name
    SELECT first_name AS name FROM contacts;    -> Here, we're renaming first_name to name

We can also use aliases when selecting multiple columns
    SELECT first_name AS user, email FROM contacts;
When selecting multiple columns, we can provide an alias for each.
    SELECT first_name AS user, email AS contact FROM contacts;
"""

print('Adding and Removing Data')
"""
We've learned about how to select specific data from a given table. In some cases, we may need to add data to a table.
INSERT INTO inserts a new row filled with new data in an existing table     -> INSERT INTO 
You have to specify the table and then the column names inside the brackets -> Users (name, email, age)
Then, VALUES lets you add specific data to the newly added row              -> VALUES("Teddy bear", o@mail.ru, 23)
    INSERT INTO Users (name, email, age) VALUES("Teddy bear", o@mail.ru, 23);   
    -> the sequence is not important as it is stated explicitly in Users (name, email, age)
    INSERT INTO Users VALUES("Teddy bear", o@mail.ru, 23);  -> the sequence of data is important in the case.
in python
    cursor.execute('INSERT INTO Users(username,email,age) VALUES (?,?,?)', ('kob', 'ex.mail.ru', '20'))
or
    for i in range(30):
        cursor.execute(
            'INSERT INTO Users(name,email,age) VALUES (?,?,?)',
            (f'newuser{i}', f'{i}ex.gmail.com', f'{30 + i}')

Apart from adding, you can also delete a row from an existing table based on a condition
    DELETE FROM Users WHERE age < 10; 
in python
    cursor.execute('DELETE FROM Users WHERE age = ?', ('29',));

You can also delete the data of an entire table by not specifying the condition. This is known as truncating
    DELETE FROM orders; 
"""
print('Update SQL table')
"""
Sometimes we need to update existing table entries
We don't want to simply INSERT a new table entry, otherwise we'll have duplicate reservations under the same name
An UPDATE statement always starts with the keyword UPDATE followed by the table name                    -> UPDATE Users
The table name is followed by the keyword SET and an expression setting a column to a specified value   -> SET age = 30
Last, a condition is added                                                                              -> WHERE name = 'Smith'
    UPDATE Users SET age = 30 WHERE name = 'Smith';
If no condition, then all column values will be updated with a new value.
    UPDATE Users SET age = 30;
in python
    cursor.execute('UPDATE Users SET age = ? WHERE username = ?', (29, 'smith'))
"""

print('SQL table Creation')
"""
Before we can start querying a database table, we need to, of course, first create the table and populate it
Next, we need to declare which columns we want to create. We add each column's name, followed by its data type
We can add IF NOT EXISTS to ensure the table is only created if it doesn't exist already to avoid errors
    CREATE TABLE IF NOT EXISTS Users (
    name INTEGER,
    email TEXT,
    );
The common column data types widely recognized across SQL databases include:
    INTEGER for whole numbers, 
    REAL for floating-point numbers, and 
    TEXT for character strings
Once the table structure is created, all that's left is to insert a few values. We've already covered this concept
We can insert as many values as we want whenever we want - use INSERT INTO...
in python
    cursor.execute('''CREATE TABLE IF NOT EXISTS Users(
    Id INTEGER PRIMARY KEY,
    Username TEXT NOT NULL,
    email TEXT NOT NULL,
    age INTEGER
    )
    ''')
"""
print('Intro into SQLite')

# in python

import sqlite3

connection = sqlite3.connect('../Module_14_Data_base/database.db')
cursor = connection.cursor()
cursor.execute('SELECT * FROM Users')
users = cursor.fetchall()
for user in users:
    print(user)

# (3, 'newuser0', '0ex.gmail.com', 30)
# (4, 'newuser1', '1ex.gmail.com', 31) ...

for user in users:
    print(f"ID: {user[0]} Name: {user[1]} Email: {user[2]} Age: {user[3]}")

for user in users:
    id, Username, email, age = user     # Unpack the tuple
    print(f" id: {id} name: {Username} email: {email} age: {age}")

print('SQL Alter')
"""
We can use ALTER TABLE to change a table directly
ALTER TABLE is a 2-part command. For the first part, type ALTER TABLE followed by the table name
We can add new columns with the ADD keyword, the new column's name address, and its datatype text. Note that ADD adds a column without data
    ALTER TABLE Users ADD address text; 
    
We can also delete existing columns with the DROP COLUMN command, followed by the name of the column to remove
    ALTER TABLE Users DROP COLUMN address;

You can rename a column with the RENAME TO command. Add the original name of the column after RENAME, and add the new name after the TO
    ALTER TABLE Users RENAME Username TO name; 
"""

print('Listing and Dropping Tables')
"""
Imagine you're an event manager and you're keeping track of everything you need to plan successful events.
You want to take a look at all the tables you have, and decide if there are any old ones you can delete.
To list the tables, we'll use sqlite_schema since we're using SQLite. sqlite_schema is a table that stores the schema of a database.
A schema contains information about a database, including details about the tables
    SELECT * FROM sqlite_schema;
A schema stores a lot of information about a database. Let's specify that we only want the tables.
    SELECT * FROM sqlite_schema WHERE type = "table";
To make a list of tables, we only need the name column.
    SELECT column FROM sqlite_schema;
Now that we have the list of tables, let's delete the entire past_events table with the DROP TABLE query
    DROP TABLE Users; 
"""

print("Filters")
"""
We can use a condition to select items that have a property within a range, like movies with a rating between 9 and 10
When writing the condition, we start with the column whose values we're checking, like age here bellow.
To check if a value is within a range, we use the keyword BETWEEN followed by a range of values
    SELECT * FROM Users WHERE age BETWEEN 30 AND 40;   -> Ranges include their borders.
"""
print("Filtering by pattern")
"""
We can use conditions to select items where a property follows a pattern, like writers with a first_name starting with a
We use the LIKE keyword to check if values in a column like first_name follow a pattern
We can only use LIKE conditions with text values, like those in the first_name column
We call the text after the LIKE keyword a pattern, like 'a%' here
A pattern is a piece of text like 'a%'
    SELECT * FROM writers WHERE first_name LIKE 'a%';   -> любое количество любых символов
% (знак процента) — это подстановочный символ (wildcard), который обозначает "любое количество любых символов" (включая ноль символов)
Matching zero or more symbols means that a pattern like 'a%' matches both 'Anne' and abbreviations like 'A' - любое количество любых символов
With a pattern like 'a' we only match the item A, Milne, since 'A' is the only first_name with no letters beside 'a'
    SELECT * FROM writers WHERE first_name LIKE 'a';    -> только отдельно и только а
Since % matches any text of any length, we can match all items' first_name values using only '%' as a pattern
    SELECT * FROM coffee WHERE aroma LIKE '%';
Where we place the wildcard matters. Запрос '%a%' выберет все записи, где в колонке aroma содержится буква 'a' в любом месте (в начале, в середине или в конце)
    SELECT * FROM coffee WHERE aroma LIKE '%a%';
Запрос WHERE name LIKE '%cc%' ищет в колонке name последовательность из двух букв 'c' подряд (как в слове "accent" или "success").
    SELECT * FROM coffee WHERE aroma LIKE '%сс%'; -> "accent" или "success"
If we want to extend matching to several values
    SELECT * FROM coffee WHERE aroma LIKE '%a%' OR aroma LIKE '%c%';
"""

print("Filtering by options")
"""
We've learned to use = to filter for items with a certain property, like customers with the country property France
    SELECT * FROM customers WHERE country = 'France';
Sometimes we want to set different value options, like customers where the country property is France or Germany
We use the IN keyword to specify options when filtering. 
After the IN keyword, we code the options between parentheses (), like 'France' and 'Germany' here. Inside the parentheses, we separate the options with commas ,.
    SELECT * FROM customers WHERE country IN ('France', 'Germany');
We can add as many options as we want. Add a comma , and the option 'Japan'
    SELECT * FROM customers WHERE country IN ('France', 'Germany', 'Japan');
Using numbers as options, like here with (0, 8), selects items with values of either 0 or 8, nothing in between
    SELECT * FROM customers WHERE orders IN (0, 8); -> % wildcards don't work with IN - IN only does exact matching
"""
print("Using AND")
"""
Sometimes we'll need to use more complex filters, like when looking for students majoring in Biology, who are also in their first year.
When filtering by multiple conditions, we start as usual by coding WHERE, followed by the first condition
We then code the logical operator AND, followed by the second condition. We use the logical operator AND to chain two or more conditions within a WHERE clause
With AND, items have to satisfy both conditions. In our case, that means students items with major = 'Biology' and year = 1. We can chain as many conditions as we want. 
    SELECT * FROM students WHERE major = 'Biology' AND year = 1;
With AND we can chain any kind of conditions, like selecting students majoring in 'Biology' that are not in their first year
    SELECT * FROM students WHERE major = 'Biology' AND year <> 1;
A condition like year >= 2 AND year <= 4 will give us items with a year between 2 and 4
    SELECT * FROM students WHERE year >= 2 AND year <= 4;
A condition like year >= 2 AND year <= 4 is equivalent to BETWEEN 2 AND 4
    SELECT * FROM students WHERE year BETWEEN 2 AND 4;
    
We can also use AND to chain conditions with BETWEEN, IN, and LIKE
    SELECT * FROM students WHERE major = 'Biology' AND year BETWEEN 2 AND 4 AND name LIKE 'K%' AND age IN (20, 21);

in python
cursor.execute('SELECT name, age FROM Users WHERE age = ? AND email = ?', (45, frodo@shire.me))
users = cursor.fetchall()
for user in users:
    print(user)
"""
print('Using OR')
"""
Just like with AND, we use the logical operator OR to chain two or more conditions.
Using OR doesn't give duplicate results. Items that satisfy both conditions, get selected only once
    SELECT * FROM students WHERE major = 'Biology' OR year = 1;     -> satisfy at least one of the conditions
We can use OR to chain any kind of conditions, like selecting students majoring in 'Biology' or students in a year <= 2
And  as with AND we can also use IN, BETWEEN, or LIKE. 
    SELECT * FROM students WHERE major = 'Biology' OR name LIKE 's%' OR year = 1;
As a special case, a condition like major = 'History' OR major = 'Physics' is equivalent to major IN ('History', 'Physics')
ID или можно id?
    В большинстве баз данных имена колонок регистрозависимы:
    MySQL (на Windows) - часто не чувствителен к регистру в именах колонок
    PostgreSQL - всегда чувствителен к регистру, если имя не в кавычках
    SQL Server - по умолчанию не чувствителен, но зависит от настроек
"""
print('Using OR')
"""
We use NOT to get all items that don't satisfy a condition
To get items that don't satisfy a condition, we code NOT between the column name and the condition's operator
We mainly use NOT with conditions like IN, BETWEEN, and LIKE
    SELECT * FROM students WHERE name NOT LIKE 'a%';
    SELECT * FROM students WHERE major NOT IN ('History', 'Physics');

"""

print('Practice')

# SELECT DISTINCT name FROM students WHERE score BETWEEN 85 AND 100 ORDER BY score DESC;
# Все три варианта РАБОТАЮТ для SQL запроса, однако, если используете ОДИНАРНЫЕ снаружи, внутри нужны ДВОЙНЫЕ и наоборот
    # cursor.execute('SELECT DISTINCT name FROM students WHERE score BETWEEN ? AND ? ORDER BY score DESC', (85, 100))
    # cursor.execute("SELECT DISTINCT name FROM students WHERE score BETWEEN ? AND ? ORDER BY score DESC", (85, 100))
# Тройные кавычки работают с любыми внутри:
    # cursor.execute("""SELECT DISTINCT name FROM students WHERE score BETWEEN ? AND ? ORDER BY score DESC""", (85, 100))

# Весь SQL-запрос должен быть одной непрерывной строкой (или тройными кавычками с переносами), а параметры передаются отдельным кортежем!
"""
import sqlite3

def get_top_students(min_score=85, max_score=100):
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()      <-- Создание курсора: курсор - это "указатель" для работы с базой данных, как ручка которой вы пишем запросы в БД
    
    query = "SELECT DISTINCT name FROM students WHERE score BETWEEN ? AND ? ORDER BY score DESC"    <-- сохраняем текст SQL запроса в переменную query, используем ? placeholders
    
    cursor.execute(query, (min_score, max_score))
    results = cursor.fetchall()
    
    conn.close()
    return results

Usage
students = get_top_students(85, 100)
"""

print('Aggregate Functions')
"""
Beyond just selecting items, we can use queries to perform operations on a table's data
One of these operations is selecting the smallest value in a column. 
To do so code MIN and the column's name between parentheses:
    SELECT MIN(price) FROM ticket;
Or for max:
    SELECT MAX(price) FROM ticket;
You'll see in the result table that the selected column is no longer price, but MAX(price):
    Result
    MAX(price)
    17
That is because we're actually selecting the result of an operation. Think of it as a mathematical operation.
Operations like MIN and MAX are called aggregate functions because they return a single result.
We can use an alias to rename the result. Here, we're renaming MIN(price) to cheapest:
    SELECT MIN(price) AS cheapest FROM ticket;
    
Another example of an aggregate function is finding the average of a column's values:
    SELECT AVG(price) FROM ticket;
"""

print('Counting & Summing up')
"""
We can use aggregate functions to find out how many items we have in a table
    SELECT COUNT(items) FROM wishlist;
To get the number of rows in a table, we use the COUNT operation.
    SELECT COUNT(*) FROM wishlist;
Like before, we can use an alias to rename our result. Code AS and the alias items
    SELECT COUNT(*) AS items FROM wishlist;

We can also count values in a column by coding a column name like price between parentheses.
When counting by column, we omit empty table cells
    SELECT COUNT(price) FROM wishlist;  <-- number of values in the column price
When counting by column, we can use DISTINCT to avoid counting duplicates.
    SELECT COUNT(DISTINCT price) FROM wishlist;
    
To sum up the number values in a column, we use the SUM operation.
    SELECT SUM (price) FROM wishlist;
"""

print('Grouping Query Results')
"""
To count how many students got each grade, we use GROUP BY. This groups our results by the different grade values.
    SELECT grade, COUNT(*)
    FROM test
    GROUP BY grade;                             <-- grades with frequencies A- 1 B- 2 C-3 D-1
When selecting the grade column, we have three different grades: A, B, and C, but many table rows because of the duplicate A B and C
By grouping the previous results by grade, we get three categories corresponding to the unique values A, B, and C:
    SELECT grade 
    FROM test 
    GROUP BY grade;                             <-- just grades: A B C D
To find out how many students got each grade, start by using COUNT(*) to count entries in the table and add GROUP BY grade.
    SELECT grade, COUNT(*)
    FROM test
    GROUP BY grade;                             <-- grades with frequencies A- 1 B- 2 C-3 D-1
Since each item describes a student and their grade, we're counting students. Rename COUNT(*) to students
    SELECT grade, COUNT(*) AS students FROM test GROUP BY grade;
We mainly use GROUP BY with aggregate functions, like AVG(), SUM(), or COUNT() like in our example.
    SELECT grade, COUNT(*) AS students
    FROM test
    GROUP BY grade;
    
    SELECT class,                       <-- показать класс
    AVG(score) AS average_score,        <-- считать среднее по колонке score
    COUNT(*) AS number_of_students      <-- считать кол-во по колонке class
    FROM student_grades
    GROUP BY class;                     <-- группировать по классу
    
    SELECT class, subject,
    AVG(score) AS average_score,
    ROUND(AVG(score), 2) AS rounded_average,  -- Round to 2 decimal places
    COUNT(*) AS students_tested
    FROM student_grades
    GROUP BY class, subject             <-- группировать по классу и далее по предмету - each unique combination gets its own row
    ORDER BY class, subject;            <-- порядок по классу и далее по предмету

    
If we're not interested in all groups and we'd like to filter some out, we can use HAVING
    SELECT grade, COUNT(*) AS students
    FROM test
    GROUP BY grade
    HAVING COUNT(*) > 1;    <-- покажет только те grades, кол-во по которым больше 1
HAVING is like a WHERE for groups. We're only selecting those groups having a students count over 1
 Key Rule:
    WHERE → filters rows (before grouping) - can use any table column
    HAVING → filters groups (after grouping) - can use aggregate functions or GROUP BY columns
"""

print('Joins')
"""
What if the data we're looking for is stored over several tables?
Before continuing, take a look at the two tables. What properties do they store?
Student links students' id to their name. enrolled connects a student's id to a class they enrolled for.
To select properties from two tables, like name from student and the matching class from enrolled, we need to join the tables.
Joining tables means matching each row of the first table to a row in the second table based on a common property.
    SELECT *
    FROM student
    JOIN enrolled
    ON student.id = enrolled.id;
We get:
    id	    name	    id	    class
    0147	Lisa Jones	0147	Math
    1008	Luz Garcia	1008	Physics
What does joining two tables mean? Matching two tables' rows based on a common property, like id above!

To join two tables, we start by selecting any one of them
    SELECT *
    FROM student
We then merge it with the second table using JOIN and a table name, like enrolled
        SELECT *
    FROM student
    JOIN enrolled
We then join the tables based on a common property like id.
The keyword ON introduces a condition that decides whether a row from student should match a row from enrolled
Notice that to access a table's property, we code the table, a full stop ., and the property name. Like here with student.id
    SELECT *
    FROM student
    JOIN enrolled
    ON student.id = enrolled.id;

We can represent the two tables' id values through circles. The colored inner part is for common id values.
JOIN is short for INNER JOIN because it only selects those rows with a common value in a specific column like id
INNER JOIN uses a common property like id to connect corresponding rows from the two tables in one result table
    SELECT *
    FROM student
    INNER JOIN enrolled
    ON student.id = enrolled.id;
    
0267, Lin Wong from students won't appear in the results. That's because there's no id value 0267 in the enrolled table.
    Result
    id	    name	    id	    class
    0147	Lisa Jones	0147	Math
    1008	Luz Garcia	1008	Physics
With INNER JOIN, rows without a matching value in the common column don't appear in the results.
JOIN by itself defaults to INNER JOIN. It's just a shorthand notation. Think of it like: JOIN = INNER JOIN (default)

Let's look at what happens with multiple matches.
We've added one more row to enrolled. The id value 1008 is now enrolled in two classes.
The item 1008,  Luz Garcia from students now has two matches in enrolled, because of the duplicate 1008
    Result
    id	    name	    id	    class
    0147	Lisa Jones	0147	Math
    1008	Luz Garcia	1008	History
    1008	Luz Garcia	1008	Physics

Rows with multiple matches appear in the result table once for each match. Like 1008, Luz Garcia showing up twice
"""
print('USING Inner Joins')
"""
So far, we've joined tables based on common columns having the same name
We can also join on differently-named columns, as long as their values are comparable. To get rid of same-name columns, we renamed id in enrolled to student_id.
This is because they store the same kind of data despite the different column names. Since id and student_id store comparable data, we can use them as the join columns.
    SELECT *
    FROM student
    INNER JOIN enrolled
    ON student.id = enrolled.student_id;
For two columns to be comparable, they have to be of the same type, like id and student_id, which store numbers.

The result table of an INNER JOIN has the columns of both tables combined, four in our case.
We can simplify the result table by selecting only some columns, like student.name and then enrolled.class.
Notice that when selecting columns in a multi-table query, we have to access them by their table name, like with student.name and enrolled.class
    SELECT student.name, enrolled.class
    FROM student
    INNER JOIN enrolled
    ON student.id = enrolled.student_id;
Result
    name	    class
    Lisa Jones	Math
    Luz Garcia	Physics
    
We can use aliasing to rename selected columns. Change student.name with AS and the alias student.
    SELECT student.name AS student, enrolled.class
    FROM student
    INNER JOIN enrolled
    ON student.id = enrolled.student_id;    
We can also alias tables inside the query to avoid repeatedly writing long table names. Rename student to s and enrolled to e.
    SELECT *
    FROM student AS s
    INNER JOIN enrolled AS e
    ON s.id = e.student_id;
We also have to use the table aliases when selecting specific columns, like with s.name to access the name column from student.
    SELECT s.name, e.class
    FROM student AS s
    INNER JOIN enrolled AS e
    ON s.id = e.student_id;
Aliasing a table like with student AS s doesn't change the original. It just helps us write shorter queries and get the same result.
Result
    name	    class
    Lisa Jones	Math
    Luz Garcia	Physics
"""
print('LEFT JOIN')
"""
We've seen that with an INNER JOIN, items that don't match the condition, like 0267, Lin Wong, aren't selected - that's because the INNER JOIN only keeps matching rows.
To get matching rows, but also keep the ones without a match from the first table, we use a LEFT JOIN.
    SELECT *
    FROM student
    LEFT JOIN enrolled
    ON student.id = enrolled.student_id;
Result
id	    name	    student_id	class
0147	Lisa Jones	0147	    Math
1008	Luz Garcia	1008	    Physics
0267	Lin Wong		                    <-- NO MATCH: ALL LEFT ROWS and MATCHING RIGHT ROWS

Notice in the diagram, that the LEFT JOIN selects the entire left table, plus the matching rows from the right table.
Left-table items will be in the results whether they have a match or not. Right-table items will appear only if they have a match in the left table.

To use a LEFT JOIN, we start by selecting a left table, like student. This table will keep all its entries.
We then code LEFT JOIN, followed by the right table, enrolled
Just like with INNER JOIN, we use ON to set a condition for matching rows from the two tables.
    SELECT *
    FROM student
    LEFT JOIN enrolled
    ON student.id = enrolled.student_id;
To further refine the result table, we can select specific columns, like student.name and enrolled.class
    SELECT student.name, enrolled.class
    FROM student
    LEFT JOIN enrolled
    ON student.id = enrolled.student_id;
Finally, we can also use column or table aliases. Rename student to s and enrolled to e.
    SELECT s.name, e.class
    FROM student AS s
    LEFT JOIN enrolled AS e
    ON s.id = e.student_id;
With LEFT JOIN, left-table items without a match, like 0267, Lin Wong, appear connected to empty table cells
Right-table items without a match, don't appear in the result table at all.

Let's look at multiple matches. We've changed the enrolled table so that there are two matches for student 1008
Like with INNER JOIN, multiple-match items appear once for every match. Notice the double 1008, Luz Garcia.
id	    name	    student_id	class
0147	Lisa Jones	0147	    Math
1008	Luz Garcia	1008	    History
1008	Luz Garcia	1008	    Physics
0267	Lin Wong	
"""

print('RIGHT JOIN')
"""
There's another join that is the opposite of a LEFT JOIN, called RIGHT JOIN.
It selects all the rows from the right table and only the matching rows from the left table.
In the result table, RIGHT JOIN selects all the rows from the right table and only the rows with a matching course_id from the left table.
When using RIGHT JOIN, only the matching rows from the left table are selected, along with all rows from the right table.
Here, the left table is courses, since the left table is always the table in our SELECT statement.
The "LEFT" and "RIGHT" keywords determine which table is preserved in its entirety.

LEFT JOIN = Preserve ALL rows from the first table (the one before LEFT JOIN - student):
    SELECT * FROM student           <-- LEFT displayed as first as in "SELECT * FROM student" statement / LEFT JOIN - LEFT is kept in its entirety
    LEFT JOIN enrolled              <-- RIGHT displayed as after JOIN / only matching rows are kept.
    ON student.id = enrolled.id;    <-- ALL rows from the students table (left table) & Matching rows from the enrolled table where the JOIN condition is true.

    id	    name	    id	        enrolled
    0147	Lisa Jones	0147	    Math
    1008	Luz Garcia	1008	    Physics
    0267	Lin Wong

RIGHT JOIN = Preserve ALL rows from the second table (the one after RIGHT JOIN)
    SELECT * FROM enrolled          <-- LEFT displayed as first as in "SELECT * FROM enrolled" statement
    RIGHT JOIN students             <-- RIGHT displayed as after JOIN / RIGHT JOIN - RIGHT is kept in its entirety
    ON enrolled.en_id = courses.course_id;

    id	    enrolled    id	    name	    
    0147	Math        0147	Lisa Jones	
    1008	Physics     1008	Luz Garcia	
                        0267	Lin Wong

The ON clause is just the matching rule - it's like saying "match these records when this condition is true." 
The order of the columns in that condition doesn't change which table is preserved.
"""

print('FULL OUTER JOIN')
"""
FULL OUTER JOIN is a combination of LEFT and RIGHT joins
FULL OUTER JOIN returns a table with all of the rows from the left, right tables, those that match and those that don't.
    SELECT * FROM user          <-- left displayed
    FULL OUTER JOIN blocked     <-- right displayed /  FULL OUTER JOIN - returns a table with both matching and not-matching rows.
    ON blocked.id = user.id;
"""

print('Subqueries with Aggregates')
"""
Let's say we want to find customers with an age over the average age. How you would do this?
First, we could use the AVG function to find the average age. This results in one number and we need to find ages greater than this number.
    SELECT AVG(age)
    FROM customers;

SQL allows us to combine queries. Queries that are part of another query are called subqueries, like the one that calculates the average.
Start by putting the AVG query into the WHERE clause of the main query. Next, wrap it with parenthesis.
Remember that a subquery must return only one value for us to be able to use a comparison operator like > here.
    SELECT first_name, last_name, email
    FROM customers
    WHERE age >
    (
     SELECT AVG(age) 
     FROM customers
    );
    
We've seen how to write queries with subqueries that use the same table. Now let's look at queries with subqueries from different tables.
here may be information from one table that we can use in another table query, like the average user age from the statistics table.
We can now find customer items with an age greater than the average by using that query as a subquery. 
    SELECT *
    FROM customer           <-- a table with customers and there age
    WHERE age > 
     (
      SELECT age 
      FROM age_statistics   <-- a table age classification
      WHERE description = 'average user age'
    );
The subquery returns the average age. We can use this age to filter entries in the customers table.

    SELECT *
    FROM store
    WHERE sales > 
    (
     SELECT target      --> a value
     FROM sales_goals   --> in this table
     WHERE description = 'outstanding'  --> corresponding to outstanding
);
"""

print('Subqueries with IN')
"""
Like queries, subqueries can also return several rows
    SELECT first_name, last_name    <-- 3. we return rows values of the columns with a match
    FROM customers
    WHERE customers.id IN   <-- 2. we match customers.id to the values of the column
    (
    SELECT customer_id      <-- 1. we select a column ov values
    FROM orders
    );
    
By selecting only customers with a customer_id present in the orders table, we get only customers that placed an order.

    SELECT * 
    FROM points 
    WHERE score IN
    (
     SELECT score
     FROM prizes
     WHERE prize = 'Pen' OR prize = 'Watch'
    );
"""
