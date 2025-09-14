class TreeNode():
    
    def __init__(self, data):
        self.data = data
        self.left_node = None
        self.right_node = None
    
def delete_node(root, value):
    if not root:
        return root
    if value < root.data:
        root.left_node = delete_node(root.left_node, value)
    elif value > root.data:
        root.right_node = delete_node(root.right_node, value)
    else: 
        #If there is only a left child
        if root.right_node is None:
            return root.left_node
        
        #If there is only a right child
        if root.left_node is None:
            return root.right_node
        
        #Both children
        temp = smallest_node(root.right_node)
        root.data = temp.data
        root.right_node = delete_node(root.right_node, temp.data)
    
def smallest_node(root):
    current_node = root
    while current_node.left_node:
        current_node = current_node.left_node
    return current_node

def pre_order(root):
    if root:
        print(root.data)
        pre_order(root.left_node)
        pre_order(root.right_node)
        
def post_order(root):
    if root:
        post_order(root.left_node)
        post_order(root.right_node)
        print(root.data)
        
def in_order(root):
    if root:
        in_order(root.left_node)
        print(root.data)
        in_order(root.right_node)