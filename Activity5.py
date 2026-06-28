hobby = ['Reading', 'Singing', 'Dancing', 'Cooking']
people = ['Alice', 'Bob', 'Charlie', 'David']

for x , y in zip(hobby, people[::-1]):
    print(x, y)