class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):
        node = Node(data)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def prepend(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first from empty list")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return node.data

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty list")
        if self.head is self.tail:
            data = self.head.data
            self.head = None
            self.tail = None
            self.size -= 1
            return data
        current = self.head
        while current.next is not self.tail:
            current = current.next
        data = self.tail.data
        current.next = None
        self.tail = current
        self.size -= 1
        return data

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def __len__(self):
        return self.size

    def __str__(self):
        return " -> ".join(str(item) for item in self.to_list())


if __name__ == '__main__':
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(40)
    linked_list.pop()
    print(f"Linked list: {linked_list}")