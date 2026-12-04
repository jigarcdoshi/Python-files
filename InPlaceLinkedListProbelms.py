class Node:
  def __init__(self, value, next=None):
    self.value = value
    self.next = next

  def print_list(self):
    temp = self
    while temp is not None:
      print(temp.value, end=" ")
      temp = temp.next
    print()
#      p curr   next 
# p  Node1 -> Node 2 

def reverse(head):
  prev = None
  curr = head  
  while curr:
    next = curr.next
    curr.next = prev 
    prev = curr
    curr = next
  return prev


def reverse_sub_list(head, p, q):
  curr = head
  prev_p = None
  i = 1 
  while i < p:
    prev_p = curr
    curr = curr.next
    i = i+1 

  def reverseList(node, k):
    prev = None 
    while node and k>0:
      next = node.next
      node.next = prev 
      prev = node 
      node = next
      k=k-1

    return prev, next
    
  prev_p.next, curr.next = reverseList(curr, (q-p+1))
  


  return head

def main():
  head = Node(2)
  head.next = Node(4)
  head.next.next = Node(6)
  head.next.next.next = Node(8)
  head.next.next.next.next = Node(10)

  print("Nodes of original LinkedList are: ", end='')
  head.print_list()
  result = reverse(head)
  print("Nodes of reversed LinkedList are: ", end='')
  result.print_list()

  head = Node(1)
  head.next = Node(2)
  head.next.next = Node(3)
  head.next.next.next = Node(4)
  head.next.next.next.next = Node(5)

  print("Nodes of original LinkedList are: ", end='')
  head.print_list()
  result = reverse_sub_list(head, 2, 4)
  print("Nodes of reversed LinkedList are: ", end='')
  result.print_list()


main()
