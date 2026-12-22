

import sys
from decimal import Decimal, InvalidOperation

if len(sys.argv)==1:
        print("No file is given. Please write file name after: python3 analyse.py <filename>")
        sys.exit(1)
else:
    try:
        with open(sys.argv[1]) as f:         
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
                    sys.exit(0)
    except FileNotFoundError:
        print("File can not be found.")
        sys.exit(1)
