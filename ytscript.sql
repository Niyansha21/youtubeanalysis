create database youtube_db;
use youtube_db;

DESCRIBE youtube_data;
CREATE TABLE categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(100)
);
INSERT INTO categories (category_id, category_name) VALUES
(1, 'Film & Animation'),
(2, 'Autos & Vehicles'),
(10, 'Music'),
(15, 'Pets & Animals'),
(17, 'Sports'),
(19, 'Travel & Events'),
(20, 'Gaming'),
(22, 'People & Blogs'),
(23, 'Comedy'),
(24, 'Entertainment'),
(25, 'News & Politics'),
(26, 'Howto & Style'),
(27, 'Education'),
(28, 'Science & Technology'),
(29, 'Nonprofits & Activism');

describe categories;
select*from categories;

SELECT c.category_name, 
       AVG(y.views) AS avg_views
FROM youtube_data y
JOIN categories c 
  ON y.category_id = c.category_id
GROUP BY c.category_name
ORDER BY avg_views DESC;
