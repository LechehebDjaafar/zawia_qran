def reversed_text(text=''):
    return text[::-1]
print(reversed_text('Hello, World!'))

def char_count(text=""):
    list_void = []
    for i in text:
        if i in list_void:
            continue
        print(f"{i} : {text.count(i)} / ",end="")
        list_void.append(i)
        
print(char_count("djaafar"))

def max_num (list_num):
    x = list_num[0]
    for i in list_num:
        if i > x :
            x = i
    return x

print(max_num([6,5,4,8,99,77,5,355,14,25,555,52]))

def even_numbers(lst):
    for i in lst :
        if  i > 0 and i%2==0:
            print(f"{i} is even")
            
print(even_numbers([1,2,3,4,5,7,5,6,7,89,9,12]))

def merge_unique(list1, list2):
    for i in list1 :
        if i not in list2:
            list2.append(i)
          
    return list2
print(merge_unique(["a","b","c","f"],["d","c","e","f","h"]))


#تحدي الحقيقي 


text = '''Artificial intelligence has become one of the most influential technologies of the modern era.
It is transforming industries by improving efficiency, reducing human error, and enabling smarter decision-making.
From healthcare and education to finance and transportation , AI systems are being integrated into everyday solutions.
However, despite its advantages, artificial intelligence also raises ethical concerns related to privacy, employment, and data security.
Understanding and managing these challenges is essential to ensure that AI development benefits society as a whole.'''

def count_words(text=''):
    lst = text.split()
    return len(lst)
     
def count_paragraf(text=''):
    lst = text.split('.')
    return len(lst)

def toll_word(text):
    lst = text.split()
    toll_word_new = lst[0]
    x = len(toll_word_new)
    for i in lst:
        if x < len(i):
            x=len(i)
            toll_word_new=i
    print(toll_word_new)
    
def count_word(text):
    lst = text.split()
    new = ''
    num=0
    for i in lst:
        if len(i) < 4:
            continue
        if text.count(i) > num:
            num =text.count(i)
            new = i 
    print(new)
    print(num)
def move_text_in_list(text):
    return text.split()
# def move_text_in_ductori(text):
    lst = text.split()
    duc = {}
    for i in lst:
        duc
print(count_words(text))
print(count_paragraf(text))
toll_word(text)
count_word(text)