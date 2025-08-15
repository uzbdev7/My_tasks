CREATE DATABASE IF NOT EXISTS university_db;
USE university_db;
CREATE TABLE Students (
    StudentID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(100) NOT NULL,
    LastName VARCHAR(100) NOT NULL,
    Age INT NOT NULL,
    Phone VARCHAR(15),
    Major VARCHAR(100),
    GPA DECIMAL(3, 2) NOT NULL,
    EnrollmentYear YEAR NOT NULL
);
INSERT INTO Students (FirstName, LastName, Age, Phone, Major, GPA, EnrollmentYear) VALUES
('Ali', 'Karimov', 20, '+998901234567', 'Computer Science', 3.80, 2022),
('Malika', 'Nazarova', 21, '+998941223344', 'Economics', 3.65, 2021),
('Javohir', 'Saidov', 19, '+998935667788', 'Software Engineering', 3.90, 2023),
('Dilnoza', 'Olimova', 22, '+998907856432', 'International Relations', 3.75, 2020),
('Bekzod', 'Xasanov', 20, '+998944445566', 'Physics', 3.50, 2022),
('Zilola', 'Rasulova', 18, '+998939998877', 'Mathematics', 3.85, 2023),
('Shohrux', 'Murodov', 23, '+998909090909', 'Law', 3.60, 2019),
('Nilufar', "To‘laganova", 21, '+998901122334', 'Psychology', 3.95, 2021),
('Sardor', 'Yuldashev', 20, '+998933311122', 'Mechanical Engineering', 3.45, 2022),
('Aziza', "G‘aniyeva", 19, '+998907654321', 'Design', 3.70, 2023),
('Rustam', 'Rahmatov', 22, '+998998877665', 'Civil Engineering', 3.55, 2020),
('Madina', 'Komilova', 21, '+998935551199', 'Linguistics', 3.90, 2021),
('Sherzod', 'Ergashev', 20, '+998901231231', 'Business Administration', 3.60, 2022),
('Zuxra', 'Solieva', 19, '+998913456789', 'Chemistry', 3.80, 2023),
('Bobur', 'Qodirov', 24, '+998998845566', 'History', 3.40, 2018);

-- First Query tabledagi userlarning eng kam yoshi 19 bolgani uchun 20 dan katta bolganlarini chiqarganman.
select * from students where Age>20;
-- Second Query
select * from students ORDER BY GPA DESC LIMIT 5; 
-- Third Query
select * from students where Phone like '+99893%' or Phone like '+99894%'; 
-- Fourth Query
select Major, COUNT(*) AS Talabalar_soni from students group by Major; 