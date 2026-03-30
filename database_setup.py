from app import db, User, Question, Score, app

with app.app_context():
    # Create all tables
    db.create_all()

    # Insert sample questions
    questions_data = [
        ('What is the time complexity of Binary Search?','O(log n)','O(n)','O(n log n)','O(n^2)','O(log n)'),
        ('Which of the following is NOT a programming paradigm?','Object-Oriented','Functional','Circular','Procedural','Circular'),
        ('What does CPU stand for?','Central Processing Unit','Central Program Utility','Computer Personal Unit','Central Processor Utility','Central Processing Unit'),
        ('Which data structure uses LIFO?','Stack','Queue','Tree','Graph','Stack'),
        ('What is the main purpose of an operating system?','Manage hardware and software resources','Display graphics','Process only documents','Connect to internet','Manage hardware and software resources'),
        ('Which sorting algorithm has the best average-case time complexity?','Merge Sort','Bubble Sort','Insertion Sort','Selection Sort','Merge Sort'),
        ('What is the maximum number of bits in a 32-bit integer?','32','64','16','128','32'),
        ('Which protocol is used for secure web communication?','HTTPS','HTTP','FTP','SMTP','HTTPS'),
        ('What does API stand for?','Application Programming Interface','Application Process Integration','Applied Programming Index','Architectural Programming Interface','Application Programming Interface'),
        ('Which of the following is a NoSQL database?','MongoDB','MySQL','PostgreSQL','Oracle','MongoDB')
    ]

    for q in questions_data:
        question = Question(question=q[0], option1=q[1], option2=q[2], option3=q[3], option4=q[4], answer=q[5])
        db.session.add(question)

    db.session.commit()

print("Database created successfully")