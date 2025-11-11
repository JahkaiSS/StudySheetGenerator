# A study tool developed by Jahkai on 11/10

# Use this to study methods of different object types for 
# unfamilar programming languages.

# pyperclip copies the output, so ctrl + v right away into your 
# word processor or notepad.

import pyperclip

def method_format(examples_per_method, *methods, **obj):
    output = ""
    if list(obj.values())[1]:
        output += f"{'Programming Language':<25} {'=':<5} {list(obj.values())[1]}\n"

 
    output += f"{'Object Type':<25} {'=':<5} {list(obj.values())[0]}\n\n"
        
    count = 0
    for method in methods:
        output += f"#{count + 1}\n"
        output += f"{'Method Name':<25} {'=':<5} {method}\n"
        output += f"{'Parameter(s)':<25} {'=':<5}\n"  
        if examples_per_method:
            output += "Examples\n"
        for i in range(examples_per_method):
            output += f"{'':>25} {'-':<5}\n"
        count += 1
    print(output)
    pyperclip.copy(output)
        

method_format(5,"charAt()","equals()","indexOf()",object_name="String", programming_lang = "Java")
