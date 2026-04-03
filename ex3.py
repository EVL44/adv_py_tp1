def build_student_profile(**kwargs):
    profile = {
        'name': kwargs.get('name', 'Unknown'),
        'age': kwargs.get('age', 18),
        'major': kwargs.get('major', 'Undeclared'),
        'grades': kwargs.get('grades', [])
    }
    try:
        if profile['age'] >= 18:
            profile['status'] = 'Adult'
        else:
            profile['status'] = 'Minor'
    except Exception as e:
        print(f"Error: {e}")
    return profile

student = build_student_profile(name="Abdelouahed", age=21, major="IISE")
print(student)