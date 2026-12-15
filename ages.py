ages=[10,20,3,5,70]
def sample(x):
    if x>18:
        return True
    else:
        return False
result=filter(sample,ages)
print(list(result))
