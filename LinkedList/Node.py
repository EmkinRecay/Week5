class Node:
    def __init__(self, Data):
        self.Data = Data
        self.Next = None


n1 = Node('Istanbul')
n2 = Node('Ankara')
n3 = Node('Izmir')
n4 = Node('Kayseri')
n5 = Node('Adana')

n1.Next = n2
n2.Next = n3
n3.Next = n4
n4.Next = n5

print(n1.Data + '--> ', end='')
print(n1.Next)
print(n2.Data + '--> ', end='')
print(n2.Next)
print(n3.Data + '--> ', end='')
print(n3.Next)
print(n4.Data + '--> ', end='')
print(n4.Next)
print(n5.Data + '--> ', end='')
print(n5.Next)

temp = n1  # Head the first element

while temp != None:
    print(temp.Data + ' --> ', end='')
    temp = temp.Next
    # Bir sonraki verinin adresini güncelliyorsun. Bu yüzden diğer verilerin adreslerini gezip verileri yazdırıyor.
print('None')

