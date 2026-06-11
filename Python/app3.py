def greeting(name):
    return f"Hi {name}"

message = greeting("Arefin Ahmed")
file = open("AR.txt", "w")
file.write(message)