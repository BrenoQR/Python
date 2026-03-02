test = '968-Maria, (D@t@ Engineer );; 27y  '.strip()
name = test[4:9].lower()
job = test[12:25].replace('@', 'a').lower()
age = test[30:32]
print(f'Name: {name} | Job: {job} | Age: {age}')