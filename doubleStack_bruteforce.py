class DoubleStack:
    def __init__(self, size):
        self.size = size # It is the size of ech stack
        self.array = [None]*(2*size) #Creating an array of double size for double stack
        self.top1 = -1 #stack 1 top pointer (strts before the array)
        self.top2 = 2*size #stack 2 top pointer (it starts after the end of the array)

    def push1(self, value):
        #check if stack 1 is full
        if self.top1 >= self.size - 1:
            print("Stack1 is overflown")
            return False
        self.top1 += 1 #Moving the top pointer forward
        self.array[self.top1] = value
        return True 
    def pop1(self):
        #check if stack1 is empty
        if self.top1 < 0:
            print("Stack1 is empty")
            return None
        value = self.array[self.top1]
        self.array[self.top1] = None
        self.top1 -= 1
        return value
    
    def push2(self, value):
        if self.top2 >= self.size:
            print("Stack2 is overflown")
            return False
        self.top2 -= 1
        self.array[self.top2] = value
        return True 
    def pop2(self):
        #check if stack2 is empty
        if self.top2 >= 2*self.size:
            print("Stack2 is empty")
            return None
        value = self.array[self.top2] #Getting the top value
        self.array[self.top2] = None
        self.top1 += 1
        return value
    
    def display(self):
        print(f"Stack 1: {[self.array[i] for i in range(self.top1+1)]}")
        print(f"Stack 2: {[self.array[i] for i in range(self.top2, 2*self.size)]}")
        print(F"Full Array: {self.array}")

stack = DoubleStack(3) #Each stack can hold 3 elements 
print("Initial State: ")
stack.display()
print("Pushing to stack 1: ")
stack.push1(10)
stack.push1(20)
stack.push1(30)

stack.display()

print("Pushing to stack 2: ")
stack.push1(100)
stack.push1(200)
stack.push1(300)

stack.display()

print(f"Popping from stack 1: ")
print(f"Popped value: {stack.pop1()}")
stack.display()
print(f"Popping from stack 2: ")
print(f"Popped value: {stack.pop2()}")
stack.display()


    

        