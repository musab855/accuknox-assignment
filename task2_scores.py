def get_students():
    """This function is used to simulate API data, not retrieved from an actual API, the function returns a list of student records"""
    result = []
    result.append(
        {"id": 123,
         "name":"Mike",
         "email":"mike@gmail.com",
         "age":20,
         "score": 80} 
    )
    result.append(
        {"id": 456,
         "name":"Asha",
         "email":"asha@gmail.com",
         "age":18,
         "score": 60} 
    )
    result.append(
        {"id": 789,
         "name":"Ravi",
         "email":"ravi@gmail.com",
         "age":19,
         "score": 52} 
    )
    result.append(
        {"id": 103,
         "name":"John",
         "email":"john@gmail.com",
         "age":20,
         "score": 78} 
    )
    result.append(
        {"id": 105,
        "name":"Rick",
        "email":"rick@gmail.com",
        "age":19,
        "score": 90} 
    )
    
    return result

def average_score(students):
    total = 0
    if not students:
        return 0
    for s in students:
        total += s["score"]
    return total / len(students)

print(average_score(get_students()))


import matplotlib.pyplot as plt

def plot_scores(students):
    names = [s["name"] for s in students] 
    scores = [s["score"]for s in students] 
    plt.bar(names, scores)
    plt.axhline(average_score(students), linestyle="--")
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.savefig("scores.png")
    print("Image saved!")
plot_scores(get_students())























