n = int(input())
Arr = list(map(int, input().split()))
passed = 0
failed = 0
for marks in Arr:
    if marks >= 35:
        passed += 1
    else:
        failed += 1
        
print(passed)
print(failed)
