x = input("enter character:")
if len(x)==len(set(x)):
    print("unique")
else:
    print("not unique")