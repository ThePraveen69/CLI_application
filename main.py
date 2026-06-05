def main():
    booksList = []

    choice = 0
    while choice != 4 :
       print("***BOOK MANAGER***")
       print("1. Add a book")
       print("2. Lookup a book")
       print("3. Display books")
       print("4. Quit")
       choice = int(input())
       if choice == 1:
           print("Adding a book.....")
           nBook = input("Enter the Name of the Book >>>>")
           nAuthor = input("Enter the Name of the Author >>>>")
           nPages = input("Enter the Number of pages of the Book >>>>")
           booksList.append([nBook , nAuthor , nPages])    

       elif choice == 2:
           print("Looking up for a book.....")
           keyword = input("Enter the search term : ")
           for book in booksList:
               if keyword in book:
                   print(book)
                   
       elif choice == 3:
           print("Displaying all books.......")
           for i in range(len(booksList)):
               print(booksList[i])

       elif choice == 4:
           print("Quitting program...")    

    print("Program Terminated!")   



if __name__ == "__main__":
    main()
