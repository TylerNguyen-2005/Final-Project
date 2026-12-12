# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```
=== Searching for notes.txt ===
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/docs
    -> entering: /root/docs/notes.txt
    <- exiting: /root/docs/notes.txt (FOUND!)
  <- exiting: /root/docs
<- exiting: /root
Result: /root/docs/notes.txt

=== Searching for missing.txt ===
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/docs
    -> entering: /root/docs/notes.txt
    <- exiting: /root/docs/notes.txt
    -> entering: /root/docs/archive
      -> entering: /root/docs/archive/old.txt
      <- exiting: /root/docs/archive/old.txt
    <- exiting: /root/docs/archive
  <- exiting: /root/docs
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
Result: None

=== Counting files ===
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: docs
    -> entering: notes.txt
    <- exiting: notes.txt
    -> entering: archive
      -> entering: old.txt
      <- exiting: old.txt
    <- exiting: archive
  <- exiting: docs
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
Total files: 3

=== Total size ===
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: docs
    -> entering: notes.txt
    <- exiting: notes.txt
    -> entering: archive
      -> entering: old.txt
      <- exiting: old.txt
    <- exiting: archive
  <- exiting: docs
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
Total size: 370

=== Tree view ===
root
  readme.txt
  docs
    notes.txt
    archive
      old.txt
  empty_folder

```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   - How recursion works is similar to find a book within several boxes. Suppose that you ordered an old and very expensive book. However, the book is encased in several boxes to keep it safe and protected. To find the book, you must search through each box on at a time. If there is another box within a box, add it into a pile of other boxes. But if the key is found, you stop searching.

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
   - You cannot treat an empty folder as an error because the program suddenly stop working if it is treated as such. Since an empty folder is a legitimate base case, it should return as an empty list or a 0; which will allow the program to continue searching in the next folder. If an empty folder returns with an error, the program does not know what to do and stop searching.

3. **A folder nested 10,000 levels deep would crash your code. Why?**
   - A folder nested 10,000 levels deep would crash because it would create a stack overload error. A stack overload occurs when the maximum recursion depth limit is reached.