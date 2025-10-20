from Node import Node


class Linked_List:
    def __init__(self):
        self.Head = None
        self.Tail = None

    def add_front(self, new):
        if self.Head is None:
            self.Head = new
            self.Tail = new
        else:
            new.next = self.Head
            self.Head = new

    def add_tail(self, new):
        if self.Tail is None:
            self.Head = new
            self.Tail = new
        else:
            self.Tail.Next = new
            self.Tail = new

    def add_between(self, new):
        pass

    def traverse(self):
        temp = self.Head
        while temp != None:
            print(temp.Data + ' --> ', end='')
            temp = temp.Next


c1 = Node('Türkiye')
c2 = Node('Azerbeycan')
c3 = Node('İtalya')
c4 = Node('Türkmenistan')

ll = Linked_List()
ll.add_front(c1)
ll.add_tail(c2)
ll.add_tail(c3)
ll.add_tail(c4)

ll.traverse()
