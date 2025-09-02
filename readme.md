# YouTube Trending Video Analysis

---

## 📌 Overview
This project analyzes YouTube data using **Python**, **MySQL**, and **Power BI**.  
It covers three main steps:

1. **Data Cleaning & Sentiment Analysis (Python)**  
2. **Database Management & Queries (MySQL)**  
3. **Data Visualization & Insights (Power BI)**  

---

## ⚙️ 1. Python – Data Cleaning & Sentiment Analysis
- Loaded raw YouTube dataset (`youtube.csv`)  
- Checked for missing values and data consistency  
- Applied **VADER Sentiment Analysis** on video **titles** and **tags**  
- Generated sentiment scores: **positive, negative, neutral**  
- Exported the cleaned dataset → [`youTube_cleaned.csv`](./youTube_cleaned.csv)  

**Script file:** [`main.py`](./main.py)  

---

## 🛢️ 2. MySQL – Database Creation & Analysis
- Created database: `youtube_db`  
- Defined tables:  
  - `youtube_data` (main dataset)  
  - `categories` (category mapping)  
- Inserted predefined YouTube categories  
- Executed SQL queries to analyze:  
  - Average views per category  
  - Most popular categories  

**SQL script:** [`ytscript.sql`](./ytscript.sql)
**Example query:**
```sql
SELECT c.category_name, 
       AVG(y.views) AS avg_views
FROM youtube_data y
JOIN categories c 
  ON y.category_id = c.category_id
GROUP BY c.category_name
ORDER BY avg_views DESC;
```

## 📊 Power BI – Dashboard & Insights
- Imported cleaned dataset ([youTube_cleaned.csv](./youTube_cleaned.csv))  
- Built interactive dashboards for:  
  - Sentiment distribution (titles & tags)  
  - Category-wise performance (views, likes, comments)  
  - KPI cards for engagement metrics  
- Added custom visuals and filters for better analysis  

**Power BI file:** [YOUTUBE.pbix](./YOUTUBE.pbix)

---

### 👩‍💻 Author
**Niyansha Dubey**  

📄 **Dashboard :** [ytdash.pdf](./ytdash.pdf)

---


