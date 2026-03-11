class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
        
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next
        
node1 = Node ('Buksan mo by Willie Revillame')
head = node1
traverseLinkedList()
        
def insertNodeAtTheGivenNode(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        prev = head
        
        while(prev.data != node):
            prev = current
            current = current.next
            
            if(current == None):
                print('The node does not exist')
                return
            
            
    newNode.next = current
    prev.next = newNode
    
node1 = Node ('Buksan mo by Willie Revillame')
head = node1

insertNodeAtTheBeginning('Ale by The Bloomfields')
traverseLinkedList()
insertNodeAtTheBeginning('Aura by IV Spades')
traverseLinkedList()
insertNodeAtTheBeginning('Tahanan by El Manu')
traverseLinkedList()
insertNodeAtTheBeginning('Synesthesia by Mayonnaise')
traverseLinkedList()
insertNodeAtTheEnd('Kay Tagal Kitang Hinintay by Sponge Cola')
traverseLinkedList()
insertNodeAtTheEnd('Mundo by IV Spades')
traverseLinkedList()
insertNodeAtTheGivenNode('Your Universe by Rico Blanco', 'Aura by IV Spades')
traverseLinkedList()