'''
QNo 8:--
SMART TEXT PROCESSING SYSTEM

A software company is developing a Smart Text Processing System for
handling user messages. Different users require different text
transformations. To avoid creating separate applications, the company
wants a menu-driven program where users can select operations according
to their requirements.

The system should continue executing until the user selects Exit.

====================================================== MENU
======================================================

===== Smart Text Processing System =====

1.  Reverse Complete String
2.  Reverse Every Word
3.  Reverse Word Order
4.  Exit

====================================================== Choice 1 :

Conditions: - Reverse the complete string - Ignore extra spaces - Keep
special characters (@,#,$,%) in their original positions - Do not use
built-in reverse functions

Example: Input: ja@va#py

Output: yp@av#aj

Test Case 1: ab@cd#ef Output: fe@dc#ba

Test Case 2: py@th#on Output: no@ht#yp

Test Case 3: java@proOutput : orpa@vaj

====================================================== Choice 2 :

Conditions: - Reverse every word separately - Words containing digits
should not be reversed - Ignore extra spaces between words - First
letter of each reversed word should become uppercase

Example: Input: java is easy123 programming

Output: Avaj Si easy123 Gnimmargorp

Test Case 1: python full stack22 developer Output: Nohtyp Lluf stack22
Repoleved

Test Case 2: hello java99 world Output: Olleh java99 Dlrow

====================================================== Choice 3 :

Conditions: - Reverse order of words - Remove duplicate words - Ignore
case while checking duplicates - Keep only first occurrence

Example: Input: Java python Java react Python

Output: React Python Java

Test Case 1: HTML CSS HTML Java CSS Output: Java CSS HTML

Test Case 2: Python React Java Python React Output: Java React Python

====================================================== Choice 4
======================================================

Program Closed Successfully
while True:
   print("============ MENU============")
   print("===== Smart Text Processing System =====")
   print("1.  Reverse Complete String")
   print("2.  Reverse Every Word")
   print("3.  Reverse Word Order")
   print("4.  Exit")
   choice=input("enter your choice")
   match choice:
      case '1':
         print("========================= Choice 1 :===========================")
         s = input("Enter string: ")

         letters = ""

         # collect only alphabets
         for ch in s:
            if ch.isalpha():
               letters = ch + letters

         result = ""

         k = 0

         for ch in s:

         # keep special characters at same position
            if ch in "@#$%":
               result += ch

            else:
             result += letters[k]
             k += 1

             print("Output:", result)
      case '2':
          print("========================= Choice 2 :===========================")
          str=input("enter the string")
          result=""
          s=str.split()
          words=len(s)-1
          while words>=0:
               if words==" ":
                   contiue
               word=s[words]
               rev=""
               i=len(word)-1
               while i>=0:
                  rev=rev+i
                  i-=1
               print(rev,end=" ")
               word-=1
                  
      case '3':
         print(" ========================= Choice 3 :===========================")
         str=input("enter your string")
         result=""
         s=str.split()
         words=len(s)-1
         prev=""
         while words>=0:
             if words not in prev:
                result=result+words
                prev=words
             else:
                contiue
             words-=1

      case '4':
          print("getting out of the loop")
          break
              


'''
while True:

    print("\n============ MENU ============")
    print("===== Smart Text Processing System =====")
    print("1. Reverse Complete String")
    print("2. Reverse Every Word")
    print("3. Reverse Word Order")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        # ================= CHOICE 1 =================
        case 1:

            print("\n========== Choice 1 ==========")

            s = input("Enter string: ")

            letters = ""

            # collect alphabets in reverse
            for ch in s:
                if ch.isalpha():
                    letters = ch + letters

            result = ""
            k = 0

            for ch in s:

                if ch in "@#$%":
                    result += ch

                elif ch == " ":
                    continue

                else:
                    result += letters[k]
                    k += 1

            print("Output:", result)

        # ================= CHOICE 2 =================
        case 2:

            print("\n========== Choice 2 ==========")

            s = input("Enter string: ")

            words = s.split()

            result = ""

            for word in words:

                # if word contains digit
                if any(ch.isdigit() for ch in word):
                    result += word + " "

                else:

                    rev = ""

                    i = len(word) - 1

                    while i >= 0:
                        rev += word[i]
                        i -= 1

                    # first letter uppercase
                    rev = chr(ord(rev[0]) - 32) + rev[1:]

                    result += rev + " "

            print("Output:", result)

        # ================= CHOICE 3 =================
        case 3:

            print("\n========== Choice 3 ==========")

            s = input("Enter string: ")

            words = s.split()

            unique = []

            # remove duplicates ignoring case
            for word in words:

                found = 0

                for u in unique:
                    if word.lower() == u.lower():
                        found = 1
                        break

                if found == 0:
                    unique.append(word)

            # reverse order
            i = len(unique) - 1

            result = ""

            while i >= 0:
                result += unique[i] + " "31 Remove duplicate words. S = "the cat and the dog" "the cat and dog"

                i -= 1

            print("Output:", result)

        # ================= EXIT =================
        case 4:

            print("Program Closed Successfully")
            break

        case _:
            print("Invalid Choice")
       