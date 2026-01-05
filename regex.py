import re
s='Ankita @ Mishra # 1234 Python Programming!'
#to fetch all lower case character
print(re.findall(r'[a-z]',s))

#to fetch all upper case character
print(re.findall(r'[A-Z]',s))

#to fetch all numbers
print(re.findall(r'[0-9]',s))

#to fetch all special character
print(re.findall(r'\W',s))

#to fetch all space character
print(re.findall(r'\s',s))

#to replace space with **
print(re.sub(r' ','**',s))

#to check valid phone number
if re.findall(r'[6-9][0-9]{9}','9365730232'):
    print("Valid phone")

#to check valid adhar number
if re.findall(r'[1-9]{4} [0-9]{4} [0-9]{4}', '5321 1708 9325 4568'):
    print("Valid Aadhaar")
    
#to check valid pancard number
if re.findall(r'[A-z]{5}[0-9]{4}[A-z]', 'ABCDE1234F'):
    print('Valid PAN card number')

#to check valid vehicle registration number
if re.findall(r'[A-Z]{2} [0-9]{2} [A-Z]{2} [0-9]{4}', 'KA 03 AF 4567'):
    print("Registered vehicle")
    
#to check valid email number
if re.findall(r'\w+\@\w+\.[A-z]{2,3}','ankitamishra2617@gmail.com'):
    print('Valid email Id')


#to fetch only indian numbers
l=['+917811191730','+616356784','+919114287349','+2112843784','+917743567840','+615783877794']
for i in l:
    if re.findall(r'^91[6-9][0-9]{9}',i):
        print("Valid phone")
        print(i)







