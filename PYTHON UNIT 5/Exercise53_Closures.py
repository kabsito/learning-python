def operation():
    def adition(a,b):
        return a-b
    return adition
answer = operation()(10,5)
print(answer)