# Lab Report — Chapter 5: Hash Tables

## Test Results

```
Maggie's number: 555-1234
Looking up Sam: Not found
Tom -> Allowed to vote
Tom -> Already voted!
Lisa -> Allowed to vote
Total duplicate vote attempts: 1
MISS: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/about
Contents of http://site.test/about
HIT: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/contact
Contents of http://site.test/contact
HIT: http://site.test/home
Contents of http://site.test/home
apple -> 10
avocado -> 20
missing key -> None
Load factor: 0.6
Simple hash -> collisions: 6 longest chain: 3
Bad hash -> collisions: 8 longest chain: 4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - A hash table works similarly to mailboxes. You, along with many other people, have a designated mailbox. Inside these mailboxes, there are specific kinds of mail that people get. Not everyone will have the same exact mail. For hash function, the hash table represents the mailboxes and the number stored in a hash table represents the mail.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
   - When lookups does not become fast is when a collision happens. Collision occurs when different keys are put into the same slot. This is a problem because it affects the performance and is inconvenient to go through.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
   - A common occurrence of this happening is with web browsers. A browser stores certain assets, such as images and files, so that the page can load instantly.
