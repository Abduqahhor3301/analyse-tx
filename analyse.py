

import sys
from decimal import Decimal, InvalidOperation


with open('transactions.csv') as f:
    next(f)
    seen=set()
    totals={}
    for line in f:
        line=line.strip().split(',')
        if len(line) < 3:
             print(f"Skipped bad row: {line}")
        else:
             try:
                 line[2]=Decimal(line[2])
                 row=tuple(line)
                 if row in seen:
                     continue
                 else:
                     if line[1] in totals:
                         totals[line[1]]+=Decimal(line[2])
                     else:
                         totals[line[1]]=Decimal(line[2])
                     seen.add(row)
             except InvalidOperation:
                 print(f"Bad operation happened with: {line[2]}")
    k=sorted(totals.items(),key=lambda pair:pair[1], reverse=True)
    for x,y in k:
        print(x, y)
