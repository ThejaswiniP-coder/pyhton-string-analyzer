text=input("enter the sentence:")
length=len(text)

print("\n----string analysis----")
print("first character:",text[0])
print("last character:",text[-1])
print("length of string:",length)

if length %2==0:
    middle=text[length//2-1:length//2+1]
    print("middle characters:",middle)
else:    
    middle=text[length//2]
    print("middle character:",middle)