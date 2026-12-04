#!/bin/python3

import os

def matchingStrings(stringList, queries):
    frequency = {}

    for string in stringList:
        frequency[string] = frequency.get(string, 0) + 1

    result = []

    for query in queries:
        result.append(frequency.get(query, 0))

    return result


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    stringList_count = int(input().strip())
    stringList = []

    for _ in range(stringList_count):
        stringList.append(input())

    queries_count = int(input().strip())
    queries = []

    for _ in range(queries_count):
        queries.append(input())

    res = matchingStrings(stringList, queries)

    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')
    fptr.close()
