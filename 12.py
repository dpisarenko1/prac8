import keyword
def name_verification_python(name):
    #Check if a string is a keyword
    if keyword.iskeyword(name):
        return False
    '''
    The isidentifier() method checks for Latin/Cyrillic characters, 
    digits, "_", and non-numeric characters(start)
    '''
    if not name.isidentifier():
        return False
    #Latin alphabet only (ASCII)
    if not name.isascii():
        return False
    return True

entered_name = input()

if name_verification_python(entered_name):
    print('Можно использовать')
else:
    print('Нельзя использовать')