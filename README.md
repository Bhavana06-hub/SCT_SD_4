# 🕸️ Web Scraper

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Completed-success)
![SkillCraft](https://img.shields.io/badge/SkillCraft-Internship-blue)

## 📌 Overview

The **Web Scraper** is a Python-based application that extracts book information from the *Books to Scrape* website and stores the collected data in a CSV file.

The scraper automatically navigates through multiple pages, collects book details, and generates a structured dataset for further analysis.

---

## ✨ Features

✅ Scrapes data from multiple web pages

✅ Extracts book title, price, and rating

✅ Stores data in CSV format

✅ Displays scraping progress

✅ Generates a preview of scraped records

✅ Simple and beginner-friendly implementation

---

## 🛠️ Tech Stack

* Python
* Requests
* BeautifulSoup (bs4)
* CSV Module

---

## 📂 Project Structure

```bash
scraper.py
products.csv
```

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/your-username/web-scraper.git
```

### Navigate to the Project Directory

```bash
cd web-scraper
```

### Install Dependencies

```bash
pip install requests beautifulsoup4
```

### Run the Program

```bash
python scraper.py
```

---

## 📊 Data Collected

The scraper extracts the following information:

| Field  | Description |
| ------ | ----------- |
| Name   | Book Title  |
| Price  | Book Price  |
| Rating | Book Rating |

---

## 🎮 Sample Output

```text
Scraping products...

Page 1 done (20 products)
Page 2 done (20 products)
Page 3 done (20 products)

Saved 1000 products to 'products.csv'

Preview:

Name                                               Price      Rating
----------------------------------------------------------------------
A Light in the Attic                               £51.77     Three
Tipping the Velvet                                 £53.74     One
Soumission                                          £50.10     One
Sharp Objects                                      £47.82     Four
Sapiens: A Brief History of Humankind              £54.23     Five
```

---

## 📁 Sample CSV Output

```csv
Name,Price,Rating
A Light in the Attic,£51.77,Three
Tipping the Velvet,£53.74,One
Soumission,£50.10,One
```

---

## 🔍 How It Works

1. Sends HTTP requests to the target website.
2. Parses HTML content using BeautifulSoup.
3. Extracts:

   * Book Title
   * Price
   * Rating
4. Stores the extracted data in a list.
5. Writes the data into a CSV file.
6. Displays a preview of the scraped records.

---

## 📖 Concepts Covered

* Web Scraping
* HTML Parsing
* HTTP Requests
* Data Extraction
* CSV File Handling
* Python Automation

---

## 🎯 Learning Outcomes

Through this project, I learned:

* How web scraping works
* Sending requests to websites
* Parsing HTML using BeautifulSoup
* Extracting structured data
* Exporting data to CSV files
* Automating repetitive data collection tasks

---

## 🏢 Internship Details

**Company:** SkillCraft Technology

**Internship Domain:** Python Programming

**Task Number:** 04

**Project Title:** Web Scraper

---

## 👩‍💻 Author

**Bhavana Gembali**

SkillCraft Technology Intern

---

### ⭐ If you found this project useful, consider starring the repository!
