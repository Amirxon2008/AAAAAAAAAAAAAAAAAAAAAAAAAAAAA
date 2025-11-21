class Composer:
    count = 0 

    def __init__(self, name, dob, country):
        self.name = name
        self.dob = dob
        self.country = country
        Composer.count += 1 

print(Composer.count)  

c1 = Composer("Ludvig van Beethoven", 1770, "Germany")
print(Composer.count)  

c2 = Composer("Wolfgang Amadeus Mozart", 1756, "Austria")
c3 = Composer("Johannes Brahms", 1833, "Germany")
print(Composer.count)  

# vazifa 2

class Employee:
    def __init__(self, full_name, **kwargs):
        
        parts = full_name.split()
        self.name = parts[0]
        self.lastname = parts[1]


        for key, value in kwargs.items():
            setattr(self, key, value)


john = Employee("John Doe")
mary = Employee("Mary Major", salary=120000)
richard = Employee("Richard Roe", salary=110000, height=178)
giancarlo = Employee("Giancarlo Rossi", salary=115000, height=182, nationality="Italian")

print(john.name)
print(mary.lastname)
print(richard.height)
print(giancarlo.nationality)

# Vazifa 3


def int_to_str(integer):
    return "{}".format(integer)
 
def str_to_int(string):
    return int(string)


print(int_to_str(4))      
print(str_to_int("4"))   
print(int_to_str(29348))  

# Vazifa 4

def is_pet_gone(items, pet_name):
    if pet_name in items:
        return pet_name.capitalize() + " is gone..."
    else:
        return pet_name.capitalize() + " is here!"


items = {"tv": 30, "timmy": 20, "stereo": 50}
print(is_pet_gone(items, "timmy")) 

# Vazifa 5

def reverse_words(s):
   
    s = s.strip()
  
    words = s.split()
  
    return ' '.join(words[::-1])


print(reverse_words("the sky is blue"))
print(reverse_words("  hello world!  "))  
print(reverse_words("a good   example")) 

# Vazifa 6

def to_scottish_screaming(text):
    result = ""
    for char in text:
        if char.lower() in "aeiou":  
            result += "E"
        else:
            result += char.upper()    
    return result

print(to_scottish_screaming("hello world"))  

print(to_scottish_screaming("Mr. Fox was very naughty"))  

print(to_scottish_screaming("Butterflies are beautiful!"))  

# Vazifa 7

def vowels(word):
    return sum(1 for char in word.lower() if char in "aeiou")

def consonants(word):
    return sum(1 for char in word.lower() if char.isalpha() and char not in "aeiou")


print(vowels('Jameel SAEB'))   
print(consonants('He|\\o mY Fr*end'))  
print(consonants("Smithsonian"))       
print(vowels("Smithsonian"))        
