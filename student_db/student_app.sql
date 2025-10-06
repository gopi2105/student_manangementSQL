-- Database
CREATE DATABASE student_management;

USE student_management;

-- Students Table
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    age INT,
    email VARCHAR(100) UNIQUE
);

-- Teachers Table
CREATE TABLE teachers (
    teacher_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    subject_specialization VARCHAR(100)
);

-- Subjects Table
CREATE TABLE subjects (
    subject_id INT PRIMARY KEY AUTO_INCREMENT,
    subject_name VARCHAR(100) NOT NULL,
    teacher_id INT,
    FOREIGN KEY (teacher_id) REFERENCES teachers(teacher_id) ON DELETE
    SET
        NULL
);

-- Marks Table
CREATE TABLE marks (
    mark_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    subject_id INT,
    marks_obtained INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id) ON DELETE CASCADE
);

-- Insert Students
INSERT INTO
    students (student_id, name, age, email)
VALUES
    (1, 'Ben Tennyson', 12, 'ben10@example.com'),
    (2, 'Shinchan Nohara', 6, 'shinchan@example.com'),
    (3, 'Doraemon', 10, 'doraemon@example.com'),
    (4, 'Nobita Nobi', 10, 'nobita@example.com'),
    (5, 'Shizuka Minamoto', 10, 'shizuka@example.com');

-- Insert Teachers
INSERT INTO
    teachers (teacher_id, name, subject_specialization)
VALUES
    (1, 'Master Roshi', 'Maths'),
    (2, 'Kakashi Hatake', 'Science'),
    (3, 'Itachi Uchiha', 'English'),
    (4, 'Jiraiya', 'History'),
    (5, 'Bulma', 'Art');

-- Insert Subjects
INSERT INTO
    subjects (subject_id, subject_name, teacher_id)
VALUES
    (1, 'Maths', 1),
    (2, 'Science', 2),
    (3, 'English', 3),
    (4, 'History', 4),
    (5, 'Art', 5);

-- Insert Marks
INSERT INTO
    marks (mark_id, student_id, subject_id, marks_obtained)
VALUES
    (1, 1, 1, 89),
    (2, 1, 2, 76),
    (3, 1, 3, 82),
    (4, 1, 4, 70),
    (5, 1, 5, 88),
    (6, 2, 1, 65),
    (7, 2, 2, 72),
    (8, 2, 3, 60),
    (9, 2, 4, 55),
    (10, 2, 5, 77),
    (11, 3, 1, 95),
    (12, 3, 2, 90),
    (13, 3, 3, 88),
    (14, 3, 4, 85),
    (15, 3, 5, 92),
    (16, 4, 1, 50),
    (17, 4, 2, 45),
    (18, 4, 3, 55),
    (19, 4, 4, 40),
    (20, 4, 5, 60),
    (21, 5, 1, 92),
    (22, 5, 2, 87),
    (23, 5, 3, 90),
    (24, 5, 4, 89),
    (25, 5, 5, 95);