# AI Project Topic Recommender

## Project Overview

The **AI Project Topic Recommender** is a Python-based application that helps students discover suitable project topics based on their skills, domain of interest, and experience level. The system uses **TF-IDF Vectorization** and **Cosine Similarity** to recommend the most relevant project ideas.

---

## Features

* Display Student List
* View Student Profile
* AI-based Project Topic Recommendation
* Search Projects by Domain
* Search Projects by Difficulty
* Save Recommended Projects to CSV
* Simple Command-Line Interface

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* TF-IDF Vectorizer
* Cosine Similarity

---

## Project Structure

```text
AI-Project-Topic-Recommender/
│── app.py
│── students.csv
│── project_topics.csv
│── recommendations.csv
│── requirements.txt
│── README.md
│── output.png
```

---

## Installation

1. Clone the repository.

```bash
git clone https://github.com/YOUR_USERNAME/AI-Project-Topic-Recommender.git
```

2. Install the required libraries.

```bash
pip install -r requirements.txt
```

3. Run the application.

```bash
python app.py
```

---

## Menu Options

1. Show Students
2. View Student Profile
3. Recommend Project Topics
4. Search Projects by Domain
5. Search Projects by Difficulty
6. Exit

---

## Sample Recommendation Process

* Enter Student ID.
* The system analyzes the student's skills.
* TF-IDF converts skills into feature vectors.
* Cosine Similarity compares student skills with project requirements.
* The Top 5 matching project topics are displayed and saved to **recommendations.csv**.

---

## Output

The application generates:

* Recommended Project Topics
* Similarity Scores
* recommendations.csv
* output.png

---

## Learning Outcomes

Through this project, I learned:

* Python Programming
* Data Processing with Pandas
* Natural Language Processing Concepts
* TF-IDF Vectorization
* Cosine Similarity
* Building AI-based Recommendation Systems
* GitHub Project Management
