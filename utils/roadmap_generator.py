
def generate_roadmap(missing_skills):

    learning_resources = {
        "django": {
            "task": "Build applications using Django",
            "resource_name": "Django Official Tutorial",
            "resource_url": "https://www.djangoproject.com/start/"
        },

        "flask": {
            "task": "Build web applications using Flask",
            "resource_name": "Flask Official Tutorial",
            "resource_url": "https://flask.palletsprojects.com/en/stable/tutorial/"
        },

        "git": {
            "task": "Learn Git commands and GitHub collaboration",
            "resource_name": "Git Official Tutorial",
            "resource_url": "https://git-scm.com/docs/gittutorial"
        },

        "sql": {
            "task": "Practice SQL queries and database operations",
            "resource_name": "W3Schools SQL Tutorial",
            "resource_url": "https://www.w3schools.com/sql/"
        },

        "java": {
            "task": "Learn Java fundamentals and OOP",
            "resource_name": "Java Learning Resources",
            "resource_url": "https://dev.java/learn/"
        },

        "python": {
            "task": "Practice Python programming fundamentals",
            "resource_name": "Python Official Tutorial",
            "resource_url": "https://docs.python.org/3/tutorial/"
        },

        "spring boot": {
            "task": "Learn Spring Boot and REST services",
            "resource_name": "Spring Boot Guides",
            "resource_url": "https://spring.io/guides"
        },

        "html": {
            "task": "Learn HTML structure and elements",
            "resource_name": "MDN HTML Guide",
            "resource_url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content"
        },

        "css": {
            "task": "Practice CSS styling and layouts",
            "resource_name": "W3Schools CSS Tutorial",
            "resource_url": "https://www.w3schools.com/css/"
        },

        "javascript": {
            "task": "Learn JavaScript fundamentals",
            "resource_name": "JavaScript Guide",
            "resource_url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
        },

        "machine learning": {
            "task": "Study machine learning algorithms",
            "resource_name": "Google Machine Learning Crash Course",
            "resource_url": "https://developers.google.com/machine-learning/crash-course"
        }
    }

    roadmap = []

    for skill in missing_skills:

        details = learning_resources.get(skill.lower())

        if details:
            roadmap.append({
                "skill": skill,
                "task": details["task"],
                "resource_name": details["resource_name"],
                "resource_url": details["resource_url"]
            })

        else:
            roadmap.append({
                "skill": skill,
                "task": f"Study and practice {skill}",
                "resource_name": "Resource not added yet",
                "resource_url": None
            })

    return roadmap
