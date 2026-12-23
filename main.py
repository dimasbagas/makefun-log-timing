import re,sys
print(sum(map(int,re.findall(r"took=(\d+)\s*ms",sys.stdin.read()))))
