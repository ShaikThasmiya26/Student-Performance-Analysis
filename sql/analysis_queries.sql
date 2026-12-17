-- Analysis queries for the cleaned student performance table (table name: students).

-- 1. Overall averages
SELECT COUNT(*) AS students,
       ROUND(AVG(Exam_Score), 2) AS avg_score,
       ROUND(AVG(Attendance), 1) AS avg_attendance,
       ROUND(AVG(Hours_Studied), 1) AS avg_hours
FROM students;

-- 2. Average score by attendance band
SELECT Attendance_Band, COUNT(*) AS students, ROUND(AVG(Exam_Score), 2) AS avg_score
FROM students GROUP BY Attendance_Band ORDER BY Attendance_Band;

-- 3. Average score by parental involvement
SELECT Parental_Involvement, COUNT(*) AS students, ROUND(AVG(Exam_Score), 2) AS avg_score
FROM students GROUP BY Parental_Involvement ORDER BY avg_score DESC;

-- 4. Average score by tutoring sessions per month
SELECT Tutoring_Sessions, COUNT(*) AS students, ROUND(AVG(Exam_Score), 2) AS avg_score
FROM students GROUP BY Tutoring_Sessions ORDER BY Tutoring_Sessions;

-- 5. Public vs private schools
SELECT School_Type, COUNT(*) AS students, ROUND(AVG(Exam_Score), 2) AS avg_score
FROM students GROUP BY School_Type;

-- 6. Effect of learning disabilities
SELECT Learning_Disabilities, COUNT(*) AS students, ROUND(AVG(Exam_Score), 2) AS avg_score
FROM students GROUP BY Learning_Disabilities;

-- 7. Top 5 student profiles: high study hours AND high attendance
SELECT Hours_Studied, Attendance, Motivation_Level, Exam_Score
FROM students WHERE Hours_Studied >= 30 AND Attendance >= 90
ORDER BY Exam_Score DESC LIMIT 5;
