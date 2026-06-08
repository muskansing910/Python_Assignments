'''
# 8. Intelligent Search Query Compressor

A search engine company wants to compress user queries.

## Rules:

* Count frequency of each character
* Display characters in sorted order
* Ignore spaces
* Case insensitive

### Input:

```text
Google Search
```

### Output:

```text
a1c1e2g2h1l1o2r1s1t1
```'''
s = input("String: ").lower()
ss = sorted(s)
prev = ""

for i in ss:

    if i == " ":
        continue

    if i not in prev:

        count = 0

        for j in ss:
            if i == j:
                count += 1

        print(i, count,end="")

        prev += i
 
       