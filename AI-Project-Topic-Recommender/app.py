import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
students = pd.read_csv("students.csv")
projects = pd.read_csv("project_topics.csv")


def show_students():
    print("\n========== STUDENT LIST ==========")
    print(students[["Student_ID", "Name", "Domain"]])


def view_student():
    sid = input("\nEnter Student ID: ").strip()

    student = students[students["Student_ID"] == sid]

    if student.empty:
        print("Student not found!")
    else:
        print("\n========== STUDENT PROFILE ==========")
        print(student.to_string(index=False))


def recommend_projects():

    sid = input("\nEnter Student ID: ").strip()

    student = students[students["Student_ID"] == sid]

    if student.empty:
        print("Student not found!")
        return

    student_skills = student.iloc[0]["Skills"]

    corpus = projects["Skills_Required"].tolist()

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(corpus)

    student_vector = vectorizer.transform([student_skills])

    similarity = cosine_similarity(student_vector, tfidf_matrix)

    projects["Similarity Score"] = similarity[0]

    recommendations = projects.sort_values(
        by="Similarity Score",
        ascending=False
    ).head(5)

    recommendations.to_csv("recommendations.csv", index=False)

    print("\n========== TOP PROJECT RECOMMENDATIONS ==========")

    print(
        recommendations[
            [
                "Project_Title",
                "Domain",
                "Difficulty",
                "Similarity Score",
            ]
        ].to_string(index=False)
    )

    print("\nRecommendations saved to recommendations.csv")


def search_domain():

    domain = input("\nEnter Domain (AI/Web/Mobile/Data Science): ").strip()

    result = projects[
        projects["Domain"].str.lower() == domain.lower()
    ]

    if result.empty:
        print("No projects found!")
    else:
        print("\n========== PROJECTS ==========")
        print(
            result[
                [
                    "Project_Title",
                    "Difficulty",
                    "Skills_Required",
                ]
            ].to_string(index=False)
        )


def search_difficulty():

    difficulty = input(
        "\nEnter Difficulty (Beginner/Intermediate/Advanced): "
    ).strip()

    result = projects[
        projects["Difficulty"].str.lower()
        == difficulty.lower()
    ]

    if result.empty:
        print("No projects found!")
    else:
        print("\n========== PROJECTS ==========")
        print(
            result[
                [
                    "Project_Title",
                    "Domain",
                    "Skills_Required",
                ]
            ].to_string(index=False)
        )


while True:

    print("\n" + "=" * 60)
    print("        AI PROJECT TOPIC RECOMMENDER")
    print("=" * 60)

    print("1. Show Students")
    print("2. View Student Profile")
    print("3. Recommend Project Topics")
    print("4. Search Projects by Domain")
    print("5. Search Projects by Difficulty")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_students()

    elif choice == "2":
        view_student()

    elif choice == "3":
        recommend_projects()

    elif choice == "4":
        search_domain()

    elif choice == "5":
        search_difficulty()

    elif choice == "6":
        print("\nThank you for using AI Project Topic Recommender!")
        print("Have a nice day.")
        break

    else:
        print("\nInvalid choice! Please try again.")