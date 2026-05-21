from flask import Flask, render_template, request, redirect
import random

app = Flask(__name__)

# =========================
# QUESTIONS DATABASE
# =========================

quiz_data = {

    "Python": {
        "Easy": [
            {
                "question": "Python keyword for function?",
                "options": ["func", "define", "def", "function"],
                "answer": "def"
            },
            {
                "question": "Which symbol is comment?",
                "options": ["//", "#", "--", "/*"],
                "answer": "#"
            },
            {
                "question": "Python is?",
                "options": ["OS", "Language", "Browser", "Compiler"],
                "answer": "Language"
            },
            {
                "question": "Which keyword is loop?",
                "options": ["repeat", "for", "loop", "iterate"],
                "answer": "for"
            },
            {
                "question": "Which datatype stores text?",
                "options": ["int", "float", "str", "bool"],
                "answer": "str"
            },
            {
                "question": "Which keyword is conditional?",
                "options": ["if", "check", "when", "verify"],
                "answer": "if"
            },
            {
                "question": "Which bracket is list?",
                "options": ["{}", "()", "[]", "<>"],
                "answer": "[]"
            },
            {
                "question": "Which keyword ends loop?",
                "options": ["stop", "break", "end", "exit"],
                "answer": "break"
            },
            {
                "question": "Python file extension?",
                "options": [".java", ".py", ".cpp", ".html"],
                "answer": ".py"
            },
            {
                "question": "Which function prints output?",
                "options": ["echo()", "display()", "print()", "show()"],
                "answer": "print()"
            },

            {
                "question": "Which operator is addition?",
                "options": ["+", "-", "*", "/"],
                "answer": "+"
            },

            {
                "question": "Boolean values are?",
                "options": ["True False", "Yes No", "1 2", "High Low"],
                "answer": "True False"
            },

            {
                "question": "Input function?",
                "options": ["scan()", "input()", "get()", "read()"],
                "answer": "input()"
            },

            {
                "question": "Which loop repeats fixed times?",
                "options": ["if", "for", "break", "pass"],
                "answer": "for"
            },

            {
                "question": "Which keyword creates class?",
                "options": ["class", "object", "define", "new"],
                "answer": "class"
            }
        ],

        "Medium": [
            {
                "question": "Which keyword handles exception?",
                "options": ["try", "error", "catch", "safe"],
                "answer": "try"
            },

            {
                "question": "Which collection is immutable?",
                "options": ["list", "set", "tuple", "dict"],
                "answer": "tuple"
            },

            {
                "question": "Which keyword imports module?",
                "options": ["include", "import", "using", "require"],
                "answer": "import"
            },

            {
                "question": "Which method adds list item?",
                "options": ["insert()", "push()", "append()", "add()"],
                "answer": "append()"
            },

            {
                "question": "Dictionary stores?",
                "options": [
                    "Key Value",
                    "Only numbers",
                    "Only text",
                    "Only list"
                ],
                "answer": "Key Value"
            }
        ],

        "Hard": [
            {
                "question": "Python supports?",
                "options": [
                    "OOP",
                    "Functional",
                    "Procedural",
                    "All"
                ],
                "answer": "All"
            },

            {
                "question": "Which keyword creates generator?",
                "options": ["yield", "return", "generate", "gen"],
                "answer": "yield"
            }
        ]
    },

    "Java": {
        "Easy": [
            {
                "question": "Java is?",
                "options": [
                    "OS",
                    "Language",
                    "Browser",
                    "Compiler"
                ],
                "answer": "Language"
            },

            {
                "question": "Java file extension?",
                "options": [".java", ".py", ".cpp", ".js"],
                "answer": ".java"
            },

            {
                "question": "Who developed Java?",
                "options": [
                    "James Gosling",
                    "Dennis",
                    "Guido",
                    "Bjarne"
                ],
                "answer": "James Gosling"
            },

            {
                "question": "Which keyword creates object?",
                "options": ["new", "make", "class", "obj"],
                "answer": "new"
            },

            {
                "question": "Java is platform?",
                "options": [
                    "Dependent",
                    "Independent",
                    "None",
                    "OS"
                ],
                "answer": "Independent"
            }
        ],

        "Medium": [
            {
                "question": "Java supports?",
                "options": [
                    "OOP",
                    "Only C",
                    "Only DB",
                    "None"
                ],
                "answer": "OOP"
            }
        ],

        "Hard": [
            {
                "question": "JVM stands for?",
                "options": [
                    "Java Virtual Machine",
                    "Java Variable Method",
                    "Joint VM",
                    "None"
                ],
                "answer": "Java Virtual Machine"
            }
        ]
    },

    "C": {
        "Easy": [
            {
                "question": "Who developed C?",
                "options": [
                    "Dennis Ritchie",
                    "Guido",
                    "James",
                    "Bjarne"
                ],
                "answer": "Dennis Ritchie"
            },

            {
                "question": "Statement ends with?",
                "options": [";", ":", ".", ","],
                "answer": ";"
            },

            {
                "question": "C language is?",
                "options": [
                    "High level",
                    "Low level",
                    "Both",
                    "None"
                ],
                "answer": "Both"
            },

            {
                "question": "Which function prints?",
                "options": [
                    "printf()",
                    "scan()",
                    "show()",
                    "echo()"
                ],
                "answer": "printf()"
            },

            {
                "question": "Header file for input/output?",
                "options": [
                    "stdio.h",
                    "math.h",
                    "conio.h",
                    "main.h"
                ],
                "answer": "stdio.h"
            }
        ],

        "Medium": [
            {
                "question": "Which loop exists in C?",
                "options": ["for", "while", "do while", "All"],
                "answer": "All"
            }
        ],

        "Hard": [
            {
                "question": "C supports pointers?",
                "options": ["Yes", "No", "Partial", "None"],
                "answer": "Yes"
            }
        ]
    },

    "C++": {
        "Easy": [
            {
                "question": "C++ supports?",
                "options": [
                    "OOP",
                    "Only DB",
                    "Only OS",
                    "None"
                ],
                "answer": "OOP"
            },

            {
                "question": "Who developed C++?",
                "options": [
                    "Bjarne",
                    "Dennis",
                    "Guido",
                    "James"
                ],
                "answer": "Bjarne"
            },

            {
                "question": "Extension of C++ file?",
                "options": [".cpp", ".py", ".java", ".html"],
                "answer": ".cpp"
            },

            {
                "question": "Which operator is scope resolution?",
                "options": ["::", "==", "++", "--"],
                "answer": "::"
            },

            {
                "question": "C++ is extension of?",
                "options": ["Java", "C", "Python", "HTML"],
                "answer": "C"
            }
        ],

        "Medium": [
            {
                "question": "Which concept is OOP?",
                "options": [
                    "Inheritance",
                    "Polymorphism",
                    "Encapsulation",
                    "All"
                ],
                "answer": "All"
            }
        ],

        "Hard": [
            {
                "question": "STL stands for?",
                "options": [
                    "Standard Template Library",
                    "Simple Template Logic",
                    "System Template Library",
                    "None"
                ],
                "answer": "Standard Template Library"
            }
        ]
    }
}

# =========================
# HOME
# =========================

@app.route('/')
def home():

    return render_template('index.html')


# =========================
# LOGIN
# =========================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']

        return render_template(
            'dashboard.html',
            languages=quiz_data.keys(),
            username=username
        )

    return render_template('login.html')


# =========================
# REGISTER
# =========================

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        return redirect('/dashboard')

    return render_template('register.html')


# =========================
# DASHBOARD
# =========================

@app.route('/dashboard')
def dashboard():

    return render_template(

        'dashboard.html',

        languages=quiz_data.keys()

    )


# =========================
# QUIZ
# =========================

@app.route('/quiz', methods=['POST'])
def quiz():

    language = request.form['language']
    level = request.form['level']
    total_questions = int(request.form['question_count'])

    # Get questions
    all_questions = quiz_data[language][level][:]

    # Shuffle randomly every time
    random.shuffle(all_questions)

    # Generate required number
    selected_questions = []

    for q in all_questions:

        if q not in selected_questions:
            selected_questions.append(q)

        if len(selected_questions) == total_questions:
            break

    timer = total_questions

    return render_template(
        'quiz.html',
        language=language,
        level=level,
        questions=selected_questions,
        timer=timer
    )

# =========================
# RESULT
# =========================

@app.route('/result', methods=['POST'])
def result():

    score = 0

    total = int(
        request.form['total']
    )

    for i in range(total):

        selected = request.form.get(f'q{i}')

        correct = request.form.get(f'correct_{i}')

        if selected == correct:

            score += 10

    return render_template(

        'result.html',

        score=score

    )


# =========================
# LOGOUT
# =========================

@app.route('/logout')
def logout():

    return redirect('/')


# =========================
# RUN APP
# =========================

if __name__ == '__main__':

    app.run(debug=True)