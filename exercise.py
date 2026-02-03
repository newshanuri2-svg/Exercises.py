class dnode():
    def __init__(self , x):
        self.Data = x
        self.next = None
        self.back = None


class dlinked_list :
    def __init__(self):
        self.head = None
    def del_after(self , x):
        if self.head is None:
            print("error")
            return
        c = self.head
        while c:
            if c.Data == x:
                if c.next :
                    a = c.next
                    c.next = a.next
                    if a.next:
                        a.next.back = c
                    del a
                    return
                print("error 1")
                return
            c = c.next
            print("not found")
    def del_x(self , x):
        if self.head is None:
            print("error")
            return
        c = self.head
        while c:
            if c.Data == x:
                if c.next is None:
                    self.del_last()
                    return
                c.back.next = c.next
                c.next.back = c.back
                del c
                return
            c = c.next
            print("not found")
            
            
            
            #fib(n)
1,1,2,3,5,8,13,
#fib(n) = fib(n-1) + fib(n-2)
#shart bazgasht :
#if (n = 1) or (n = 2) :
#meqdar bazgasht :
#1
def fib(n):
    if n==1 or n==2:
        return 1
    return fib(n-1) + fib(n-2)




    for i in range (n):
        for j in range(n):
            for k in range(n):
                c[i,k] = c[i,k] + a[i,j] *[j.k]


def test(a,b):
    if a>b :
        return a*b
    return test(a , b-2) + test(a-1 , b-3) +6
test(3,7)
    
    
    
    
    
    
    "تابع پیجیدگی زمانی تکه برنامه زیر را بنویسید"
for i in range(0,n+3,3):
    t=t+5 
    l=2*l 

    F(n) = 2/3(n+3) = 0.6 n + 2    
    
    
    
    #node گره
class node :
    def __init__(self , d):
        self.Data = d
        self.next = None




class linked_list :
    def __init__(self):
        self.head = None
    def insert_frist(self , x):
        if self.head == None:
            self.head = node(x)
        else:
            a = node(x)
            a.next = self.head
            self.head = a     
    def insert_last(self , x):
        if self.head is None:
            self.head = node(x)
        else:
            a = node(x)
            c = self.head
            while c.next:
                c = c.next 
            c.next = a
    def insert_after(self , x, y):
        if self.head is None:
            print("list is empty")
        else:
            c = self.head
            while c:
                if c.Data == x:
                    a = node(y)
                    a.next = c.next
                    c.next = a
                c = c.next
            print("not found")
#رفع ایراد
#    def insert_after(self , x, y):
#        if self.head is None:
#            print("list is empty")
#        else:
#            f = True
#            c = self.head
#            while c:
#                if c.Data == x:
#                    a = node(y)
#                    a.next = c.next
#                    c.next = a
#                    f = False
#                c = c.next
#            if flag:
#                print("not found")
    def insert_after(self , x, y):
        if self.head is None:
            print("list is empty")
        else:
            c = self.head
            while c:
                if c.Data == x:
                    a = node(y)
                    a.next = c.next
                    c.next = a
                    return
                c = c.next
            print("not found")    

    def insert_after(self , x, y):
        if self.head is None:
            print("list is empty")
            return
        if self.head.Data == x:
            self.insert_frist(y)
            return
        c = self.head
        while c.next:
                if c.next.Data == x:
                    a = node(y)
                    a.next = c.next
                    c.next = a
                    return
                c = c.next
                print("not found")                      

    def insert_befor(self , x, y):
        if self.head is None:
            print("list is empty")
            return
        if self.head.Data == x:
            self.insert_frist(y)
            return
        while c.next:
            if c.next.Data == x:
                a = node(y)
                a.next = c.next
                c.next = a
                return
            c = c.next
        print("not found")
                                                                                                                                              


"تابع پیچیدگی زمانی الگوریتم زیر را محاسبه کنید"
a = 5
for i in range (n):
    p=t
    t=l+6
l = 2 + l

F(n) = 2 n + 2




class CircularQueue:
    def __init__(self, limit):
        self.Q = [None] * limit
        self.limit = limit
        self.front = -1
        self.rear = -1
    
    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return (self.rear + 1) % self.limit == self.front
    
    def enqueue(self, data):
        if self.is_full():
            return -1 
        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.limit
        self.Q[self.rear] = data
    
    def dequeue(self):
        if self.is_empty():
            return -1
        removed = self.Q[self.front]
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.limit
        return removed
    
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        print("Circular Queue:")
        i = self.front
        while True:
            print(self.Q[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.limit
            print()
            
            
            
            class Queue:

    def __init__(self, max):
        self.list = [None] * max
        self.front = -1
        self.rear = -1
    def ins(self, x):
        if (self.rear + 1) % len(self.list) == self.front:
            print('Queue is full')
            return
        if self.front == -1:
            self.front = 0
            self.rear = 0
            self.list[self.rear] = x
            return
        self.rear = (self.rear + 1) % len(self.list)
        self.list[self.rear] = x
    def Delete(self):
        if self.front == -1:
            print('Queue is empty')
            return
        if self.front == self.rear:
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        k = self.list[self.front]
        self.front = (self.front + 1) % len(self.list)
        return k
    def is_Full(self):
        if (self.rear + 1) % len(self.list) == self.front :
            print('Your list is Full')
            return 
        print("Your queue is not full yet")
    def is_Empty(self):
        if self.front == -1:
            print('Your list is Empty')
            return 
        print("Your queue is not empty yet")


#Creating a queue with a capacity of 3
test = Queue(3)

#Inserting numbers
test.ins(10)
print(test.list)
test.ins(20)
print(test.list)
test.ins(30)
print(test.list)

#Testing if the queue is full
test.is_Full()

#Deleting an element from the queue
test.Delete()

#Testing if the queue is full
test.is_Full()

#Checking rear and front
print(test.list)
print("Front is =", test.front)
print("Rear is =", test.rear)







class Stack :
    def __init__(self, limit = 1000):
        self.st = []
        self.lim = limit

    def push (self, x) :
        if len (self.st) >= self.lim :
            print('stack is full')
            return -1
        self.st.append(x)
        
    def pop (self):
        if len (self.st) == 0 :
            print('stack is empty')
            return -1
        return self.st.pop()
    
    def peek (self):
        if len (self.st) == 0:
            print('stack hs empty')
            return -1
        return self.st[-1]
    

test = Stack(10)
test.push(23)
test.push(15)
test.push(47)
print(test.st)

k = test.pop()
print(k)

k = test.peek()
print(k)




class node: 
    def __init__ (self, d):
        self.data = d
        self.next = None

class linked_list :
    def __init__ (self): 
        self.head = None

    def insert_first (self, x):
        if self.head == None:
            self.head = node(x)
        else:
            a = node(x)
            a.next = self.head
            self.head = a

    def insert_last (self, x):
        if self.head == None:
            self.head = node(x)
        else:
            a = node(x)
            c = self.head
            while c.next : 
                c = c.next
            c.next = a

    def insert_after (self,x ,y ):
        if self.head == None:
            print("list is empty")
            return
        else:
            c = self.head
            while c:
                if c.data == x:
                    a = node(y)
                    a.next = c.next
                    c.next = a
                    return
                c = c.next 
            print("not found")

    def insert_befor (self, x, y):
        if self.head == None:
            print("list is empty")
            return
        else:
            c = self.head
            if self.head.data == x:
                self.insert_first(y)
                return
            while c.next :
                if c.data == x:
                    a = node(y)
                    a.next = c.next
                    c.next = a
                    return
                c = c.next
            print("not found")
        
    def del_first (self):
        if self.head == None:
            print("error 0")
            return
        c = self.head
        self.head = c.next
        del c

    def del_last (self):
        if self.head == None:
            print("error 0")
            return
        if self.head.next is None:
           self.del_first()
           return
        c = self.head
        while c.next.next :
            c = c.next 
        del c.next
        c.next = None

    def del_after (self, x):
        if self.head is None:
            print("error 0")
            return
        if self.head.next is None:
            print("error 1")
            return
        c = self.head
        while c.next.next:
            if c.data == x:
                a = c.next
                c.next = a.next
                del a
                return
            c = c.next
        print("not found")

    def del_befor (self, x):
        if self.head is None:
            print("error 0")
            return
        if self.head.data == x: 
            print("print x1")
            return
        if self.head.next is None:
            print("error 1")
            return
        if self.head.next.data == x:
            self.del_first()
            return
        if self.head.next.next is None:
            print("error 2")
            return
        c = self.head
        while c.next.next.next :
            if c.next.next.data == x:
                a= c.next
                c.next = a.next
                del a
                return
            c = c.next
        print ("not found")

    def del_x (self, x):
        if self.head is None:
            print("error 0")
            return
        if self.head.data == x:
            self.del_first()
            return
        c = self.head
        while c.next :
            if c.next.data == x:
                a = c.next 
                c.next = a.next 
                del a
                return
            c = c.next
        print ("not found")

    def del_all (self):
        while self.head :
            self.del_first()
        
    def print_primes (self):
        c = self.head
        while c:
            n = c.data
            if n > 1:
                is_Prime = True
                for i in range (2, int(n**0.5) + 1):
                    if n % i == 0 :
                        is_Prime = False
                        break
                    if is_Prime :
                        print(n)
            c = c.next


doom = linked_list()
doom.insert_first(1)
doom.insert_last(3)
doom.insert_last(6)
doom.insert_last(8)
doom.insert_last(13)
doom.insert_last(17)
doom.insert_last(19)


doom.print_primes()






"تکه برنامه ای بنویسید که دارای تابع پیچیدگی زمانی زیر باشد"
F(n) = 3n**2 + 4n-8 ____ 4(n-2)
    for i in range(n):
        for i in range(n):
            print(i)
            print(j)
            print(i+j)
    for i in range(n-2)
        a=b 
        b=c 
        c=d 
        d=e



#for i in range(n):
#    for i in range(n):
#        p=k 
#    t=s 

#F(n) = n**2 + n        

# n**2 به معنای (n) به توان دو






"فرمول"
for i in range(start,stop,step):
    k = ...

F(n) = k/step (stop - start)



"تمرین"
for i in range(10,2*n+6,5):
    p=k 
    k=s 
    j=l 

F(n) = 3/5(2 n-4) = 1.2 n - 2.4







class Queue:
    def __init__(self ,max = 100):
        self.list=[None]* max
        self.front = -1
        self.rear = -1
    def insert(self,x):
        if self.rear >= len(self.list) -1 :
            print("Queue is Full")
            return
        if  self.front == -1 :
            self.front+= 1 
            self.rear+= 1
            self.list[list.rear] = x
            return
        self.rear+= 1 
        self.list[self.rear] = x
    def Del(self):
        if self.front == -1 :
            print("Queue is empty")
            return     
        if  self.front == self.rear :
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        k = self.list[self.front]
        self.front+= 1
        return k
    


test = Queue(3)
test.insert(57)
test.insert(32)
test.insert(44)
test.insert(39) #Queue is Full
test.Del()
test.insert(39) #Queue is Full





class C_Queue:
    def __init__(self, max):
        self.list = [] * max
        self.front = -1
        self.rear = -1
    def  insert(self , x):
        if (self.rear +1) % len(self.list) == self.front:
            print("Queue is full")
            return
        if  self.front == -1:
            self.front = 0
            self.rear = 0
            self.list[0] = x
            return
        self.rear=(self.rear +1) % len(self.list)
        self.list[self.rear] = x
    def delete(self):
        if self.front == -1:
            print("Queue is empty")
            return
        if self.front == self.rear:
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        k = self.list[self.front]
        self.front = (self.front +1) % len (self.list)
        return k
    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return (self.rear +1) % len (self.list) == self.front
    
    



class C_Queue:
    def __init__(self, max = 100):
        self.list = [] * max
        self.front = -1
        self.rear = -1
    def  insert(self , x):
        if (self.rear +1) % len(self.list) == self.front:
            print("Queue is full")
            return
        if  self.front == -1:
            self.front = 0
            self.rear = 0
            self.list[0] = x
            return
        self.rear=(self.rear +1) % len(self.list)
        self.list[self.rear] = x
    def delete(self):
        if self.front == -1:
            print("Queue is empty")
            return
        if self.front == self.rear:
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        k = self.list[self.front]
        self.front = (self.front +1) % len (self.list)
        return k
    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return (self.rear +1) % len (self.list) == self.front
    
    def show_valid(self):
        if self.rear >= self.front:
            for i in range(self.front , self.rear+1 , 1):
                print(self.list[i])
        else:
            for i in range(self.front , len(self.list) , 1):
                print(self.list[i])
            for i in range(self.rear +1):
                print(self.list[i])

    def show_invalid(self):
        if self.front == -1:
            for i in range(len(self.list)):
                print(self[i])
                return
            i = (self.rear+1) % len (self.list)
            while i != self.front:
                print(self.list[i])
                i = (i +1) % len (self.list)

    def Find(self , x):
        if self.is_empty():
            return
        i = self.front
        if self.list[i] == x:
            return i
        while i != self.rear:
            i = (i +1) % len(self.list)
            if self.list[i] == x:
                return i
            
    def raplace(self , x , y):
        if self.is_empty():
            return
        i = self.front
        if self.list[i] == x:
            self.list[i] = y
        while i != self.rear:
            i = (i +1) % len (self.list)
            if self.list[i] == x:
                self.list[i] = y                   
           







"کوییز"
for i in range(n):
    for j in range(i,n,1):
        k=p 
        print(k)
        print(p)

n+(n-1)+(n-2)+...+1
1 + 2 + 3 + ...+ n 
(n+1)+(n+1)+(n+1)+...+(n+1)
= n (n+1) / 2

F(n) = 3/2(n)(n+1)
     = 1.5 n**2 + 1.5 n 





"تکه برنامه ای بنویسید که دارای تابع پیچیدگی زمانی زیر باشد"
F(n) = 1.3 n**2 + 6 n + 2
      4/3 n**2 + 6 n + 2

for i in range(n):
    for j in range(0,n,3):
        ...
        ...
        ...
        ...  
    ...
    ...
    ...
    ...
    ...
    ...    
...
...


#هر کدوم از نقطه چین ها یک دستور هستند


#for i in range(0,n,3):
#    for i in range(-1,n,3):
#         ...
#         ...
#    ...
#    ...
#    ...
#    ...

#F(n) = 1/3 (n-0) * (n+1) * 2 + 4/3 n 
#     = 2/9 n**2 + 14/9 n       
# ***مثال دانشجو بود***  
      
            
              
              
              
              "تابع پیچیدگی تکه برنامه زیر را بنویسید"
while n > 1 :
    n = n // 2

F(n) = log n 2 

2**7 = 128
log 2**7 = logn = 7







class stack : 
    def __init__(self , limit = 1000):
        self.st=[]
        self.lim = limit
    def push(self , x):
        if len(self.st) >= self.lim:
           print("stack is full")
           return -1
        self.st.append(x)
    def pop(self):
        if len(self.st) == 0 :
            print("stack is empty")
            return -1
        return self.st.pop()
    def peek(self):
        if len(self.st) == 0 :
            print("stack is empty")
            return -1
        return self.st[-1]
         





test = stack(10)
test.push(57)
test.push(126)
test.push(-10)
k=test.peek()




#"ایندکس(x) های درون پشته را برگرداند."
def find(self,x):
    for i in range(len(self.st)):
        if self.st[i] == x :
           print(i)

#"اولین شامل  (x) را برگرداند"
def find1(self,x):
    for i in range(len(self.st)):
        if self.st[i] == x :
           print(i)
           return

"اخرین ایندکس شامل (x) را چاپ کند"
def find2(self,x):
    for i in range(len(self.st)-1,-1,-1) :
        if self.st[i] == x :
            print(i)
            return
def find2_n(self,x):
    for i in range(len(self.st)):
        if self.st[i] == x :
            p=i
    print(p)                

def find2_n(self,x):
    list=[]
    for i in range(len(self.st)):
        if self.st[i] == x :
            list.append(i)
    print(list[2])
def replace(self,x,y):
    for i in range(len(self.st)):
        if self.st[i] == x :
            self.st[i]=y
                                




class dnode():
    def __init__(self , x):
        self.Data = x
        self.next = None
        self.back = None


class dlinked_list :
    def __init__(self):
        self.head = None

    def ins_frist(self , x):
        if self.head is None:
            self.head = dnode(x)
        a = dnode(x)
        a.next = self.head
        self.head = a
        a.next.back = a
    def ins_last(self , x):
        if self.head is None:
            self.ins_frist(x)
            return
        c = self.head
        while c.next:
            c = c.next
        a = dnode(x)
        c.next = a
        a.back = c
    def ins_after(self , x ,y):
        if self.head is None:
            print("error")
            return
        c = self.head
        while c :
            if c.Data == x:
                if c.next is None:
                    self.ins_last(y)
                    return
                a = dnode(y)
                a.next = c.next
                c.next = a
                a.next.back = a
                a.back = c
                return
            c = c.next
            print("not found")
    def ins_befor(self , x , y):
        if self.head is None:
            print("error")
            return
        c = self.head
        while c:
            if c.Data == x:
                if c.back is None:
                    self.ins_frist(y)
                    return
                a = dnode(y)
                a.next = c
                c.back.next = a
                a.back = c.back
                c.back = a
                return
            c = c.next
            print("not found")
    def del_first(self):
        if self.head is None:
            print("error")
            return
        c = self.head
        self.head = c.next
        del c
        if self.head:
            self.head.back = None
    def del_last(self):
        if self.head is None:
            print("error")
            return
        c = self.head
        while c.next:
            c = c.next
        if c.back is None:
            self.del_first()
            return
        c.back.next = None
        del c
    def del_befor(self , x):
        if self.head is None:
            print("error")
            return
        if self.head.Data == x:
            print("error")
            return
        c = self.head
        while c :
            if c.Data == x:
                a = c.back
                c.back = a.back
                if a.back:
                    a.back.next = c
                del a
                return
            c = c.next
            print("x not found")
                                                   






class Tree_Node :
    def __init__(self , x):
        self.Data = x
        self.Lchild = None
        self.Rchild = None
#تابع بازگشتی بنویسید که تعداد برگ های درخت باینری روت را محاسبه کند
def Count_leaves(root):
    if root is None:
        return 0
    if 2 :
#       if root.Lchild is None :
#           and root.Rchild is not None:
#       if root.Rchild is None:
#           and root.Lchild is not None:                
        return 1
    return Count_leaves(root.Lchild) + Count_leaves(root.Rchild)

#تابع بازگشتی بنویسید که گره های درجه یک ، درخت باینری را محاسبه کند
def Count_1Deg(root):
    if root is None:
        return 0
    if root.Lchild:
        return 1
    if root.Rchild:
        return 1
    return Count_1Deg(root.Lchild) + Count_1Deg(root.Rchild)   

def Count_2Deg (root):
    if root is None:
        return 0
    if root.Lchild:
        return Count_2Deg(root.Lchild)
    if root.Rchild:
        return Count_2Deg(root.Rchild)
    return Count_2Deg(root.Lchild) + Count_2Deg(root.Rchild)

#تابعی بازگشتی بنویسید که حاصل جمع تمامی داده های یک درخت دودویی را بازگرداند
def sum_Tree(root):
    if root is None:
        return 0
    if root.Lchild:
        return sum_Tree(root.Lchild) + root.Data
    if root.Rchild:
        return sum_Tree(root.Rchild) + root.Data
    return sum_Tree(root.Lchild) + sum_Tree(root.Rchild) + root.Data

#تابعی بازگشتی بنوبسید که تعداد نود های یک درخت باینری را بازگرداند
def Count(root):
    if root is None:
        return 0
    return 1+ Count(root.Lchild) + Count(root.Rchild)

def pre(root):
    if root is None:
        return
    print(root.Data)
    print(root.Lchild)
    print(root.Rchild)       

#تابعی بازگشتی بنویسید که مقدار تارگت را در یک درخت جستجو کند
def search(root , t):
    if root is None:
        return False
    if root.Data == t:
        return True
    return search(root.Lchild) or search(root.Rchild)      

#تابعی بازگشتی بنویسید که مقدار حداکثر یک درخت را بازگرداند
def max_t(root):
    if root is None:
        return float("inf")
    return max(max_t(root.Lchild) , max_t(root.Rchild) , root.Data)
def count(root):
    if root is None:
        return 0
    return 1+ count(root.left) + count(root.right)
 




def BFS(graph , start):
    queue = [start]
    visited = {start}
    while queue:
        vertex = queue.pop(0)
        for ne in graph[vertex]:
            visited.add(ne)
            queue.append(ne)


    return visited

def DFS(graph , start , visited):
    visited[start] = True
    for ne in graph[start]:
        if not visited[ne]:
            DFS(graph , ne , visited)

def sort1(A):
    B = [] *len(A)
    for i in range(len(A)):
        for j in range(1 , len(A)):
            if A[j] < min:
                min = A[j]
                k = j
        B[i] = min
        A[k] = float("inf")
    return B 

def Bubble(A):
    for i in range(len(A)-1):
        for j in range(len(A)-1):
            if A[j] > A[j+1]:
                A[j], A[j+1] = A[j+1] , A[j]                       
                
                
                
                
                
                
                # ---------- Sudoku Solver ----------
class Sudoku:
    def __init__(self, board):
        self.board = board

    def is_valid(self, row, col, num):
        for i in range(9):
            if self.board[row][i] == num or self.board[i][col] == num:
                return False
        start_row, start_col = 3*(row//3), 3*(col//3)
        for i in range(3):
            for j in range(3):
                if self.board[start_row+i][start_col+j] == num:
                    return False
        return True

    def solve(self):
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    for num in range(1, 10):
                        if self.is_valid(row, col, num):
                            self.board[row][col] = num
                            if self.solve():
                                return True
                            self.board[row][col] = 0
                    return False
        return True

    def print_board(self):
        for row in self.board:
            print(row)
        print()


# ---------- 8 Queens ----------
class EightQueens:
    def __init__(self):
        self.board = [[0]*8 for _ in range(8)]

    def safe(self, row, col):
        for i in range(row):
            if self.board[i][col] == 1:
                return False
        i, j = row-1, col-1
        while i>=0 and j>=0:
            if self.board[i][j] == 1:
                return False
            i -= 1
            j -= 1
        i, j = row-1, col+1
        while i>=0 and j<8:
            if self.board[i][j] == 1:
                return False
            i -= 1
            j += 1
        return True

    def solve(self, row=0):
        if row == 8:
            self.print_board()
            return True
        for col in range(8):
            if self.safe(row, col):
                self.board[row][col] = 1
                if self.solve(row+1):
                    return True
                self.board[row][col] = 0
        return False

    def print_board(self):
        for row in self.board:
            print(row)
        print()


# ---------- Count Islands ----------
class Islands:
    def __init__(self, matrix):
        self.matrix = matrix

    def dfs(self, i, j):
        if i<0 or i>=len(self.matrix) or j<0 or j>=len(self.matrix[0]) or self.matrix[i][j]==0:
            return
        self.matrix[i][j] = 0
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        for di,dj in dirs:
            self.dfs(i+di,j+dj)

    def count_islands(self):
        count = 0
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[0])):
                if self.matrix[i][j]==1:
                    self.dfs(i,j)
                    count += 1
        return count


# ---------- DFS in Binary Tree ----------
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self, root):
        self.root = root

    def dfs(self, node=None):
        if node is None:
            node = self.root
        if node is None:
            return
        print(node.val)
        self.dfs(node.left)
        self.dfs(node.right)


# ---------- Example Usage ----------
if name == "__main__":
    # Sudoku example
    sudoku_board = [
        [5,3,0,0,7,0,0,0,0],
        [6,0,0,1,9,5,0,0,0],
        [0,9,8,0,0,0,0,6,0],
        [8,0,0,0,6,0,0,0,3],
        [4,0,0,8,0,3,0,0,1],
        [7,0,0,0,2,0,0,0,6],
        [0,6,0,0,0,0,2,8,0],
        [0,0,0,4,1,9,0,0,5],
        [0,0,0,0,8,0,0,7,9]
    ]
    sudoku = Sudoku(sudoku_board)
    sudoku.solve()
    sudoku.print_board()

    # 8 Queens example
    queens = EightQueens()
    queens.solve()

    # Count islands example
    matrix = [
        [1,1,0,0],
        [0,1,0,0],
        [0,0,1,1],
        [1,0,0,1]
    ]
    islands = Islands(matrix)
    print("Number of islands:", islands.count_islands())

    # Binary tree DFS example
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.
    right = Node(5)
    tree = BinaryTree(root)
    print("DFS of binary tree:")
    tree.dfs()






class GraphD:
    def __init__(self, n):
        self.M = [[0] * n for _ in range(n)]

    def insertEdge(self, s, t):
        if s < len(self.M[0]) and t < len(self.M[0]):
            self.M[s][t] = 1

    def delEdge(self, s, t):
        if s < len(self.M[0]) and t < len(self.M[0]):
            self.M[s][t] = 0

    def bfs(self, start):
        visited = [False] * len(self.M)
        queue = [start]
        visited[start] = True
        print("BFS path:", end=" ")
        while queue:
            node = queue.pop(0)
            print(node, end=" ")
            for i in range(len(self.M[node])):
                if self.M[node][i] == 1 and not visited[i]:
                    queue.append(i)
                    visited[i] = True
        print()

    def dfs(self, start, visited=None):
        if visited is None:
            visited = [False] * len(self.M)
        print(start, end=" ")
        visited[start] = True
        for i in range(len(self.M[start])):
            if self.M[start][i] == 1 and not visited[i]:
                self.dfs(i, visited)

    def display(self):
        print("Directed Graph Matrix:")
        for row in self.M:
            print(row)
            
            
            
            
            
            
            
class Graph:
    def __init__(self, n):
        self.M = [[0] * n for _ in range(n)]

    def insertEdge(self, s, t):
        if s < len(self.M[0]) and t < len(self.M[0]):
            self.M[s][t] = 1
            self.M[t][s] = 1

    def delEdge(self, s, t):
        if s < len(self.M[0]) and t < len(self.M[0]):
            self.M[s][t] = 0
            self.M[t][s] = 0

    def countEdge(self):
        c = 0
        for i in range(len(self.M[0])):
            c += sum(self.M[i])
        c = c / 2
        print(c)

    def bfs(self, start):
        visited = [False] * len(self.M)
        queue = [start]
        visited[start] = True
        print("BFS path:", end=" ")
        while queue:
            node = queue.pop(0)
            print(node, end=" ")
            for i in range(len(self.M[node])):
                if self.M[node][i] == 1 and not visited[i]:
                    queue.append(i)
                    visited[i] = True
        print()

    def dfs(self, start, visited=None):
        if visited is None:
            visited = [False] * len(self.M)
        print(start, end=" ")
        visited[start] = True
        for i in range(len(self.M[start])):
            if self.M[start][i] == 1 and not visited[i]:
                self.dfs(i, visited)

    def display(self):
        print("Undirected Graph Matrix:")
        for row in self.M:
            print(row)
            
            
            
            
            
            
            
            class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CLinkedList:
    def __init__(self):
        self.head = None

    def insert_first(self, data):
        a = Node(data)
        if self.head is None:
            self.head = a
            a.next = self.head 
            return
        
        a.next = self.head
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = a
        self.head = a

    def insert_last(self, data):
        a = Node(data)
        
        if self.head is None:
            self.head = a
            a.next = self.head
            return
        
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = a
        a.next = self.head

    def insert_after(self, x, data):
        if self.head is None:
            print("empty")
            return
        
        temp = self.head
        while temp.data != x:
            if temp.next == self.head:
                print("your data not found")
                return
            temp = temp.next
            
        a = Node(data)
        a.next = temp.next
        temp.next = a

    def delete_first(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next == self.head:
            del (self.head)
            self.head = None
            return
        
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
            
        temp.next = temp.next.next
        del(self.head)
        self.head = temp.next

    def delete_last(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next == self.head:
            del(self.head)
            self.head = None
            return None

        temp = self.head
        while temp.next.next != self.head:
            temp = temp.next
        del(temp.next)
        temp.next = self.head

    def delete_after(self, x):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next == self.head:
                print("your data not found")
                return
            temp = temp.next
        t = temp.next
        temp.next = t.next
        del(t)

    def delete(self, x):
        if self.head is None:
            print("empty")
            return None

        elif self.head.next == self.head:
            if self.head.data == x:
                del(self.head)
                self.head = None
                return
            else:
                print("your data not found")
                return
            
        temp = self.head
        while temp.next.data != x:
            if temp.next == self.head:
                print("your data not found")
                return None
            temp = temp.next
            
        t = temp.next
        temp.next = t.next
        del(t)

#  write replace method
    def replace(self, old_data, new_data):
        if self.head is None:
            print("empty")
            return None
        temp = self.head
        while temp.data != old_data:
            if temp.next == self.head:
                print("your data not found")
                return None
            temp = temp.next
        temp.data = new_data
        
        
        
        
        
        
        
        class dNode:
    def __init__(self, data):
        self.back = None
        self.data = data
        self.next = None
        
class dLinkedList:
    def __init__(self):
        self.head = None

    def insert_first(self, data):
        a = dNode(data)
        if self.head is None:
            self.head = a
            return
        
        a.next = self.head
        a.next.back = a
        self.head = a

    def insert_last(self, data):
        a = dNode(data)
        if self.head is None:
            self.head = a
            return
    
        temp = self.head
        while temp.next != None:
            temp = temp.next
        temp.next = a
        a.back = temp

    def insert_after(self, x, data):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        a = dNode(data)
        if temp.next:
            a.next = temp.next
            temp.next = a
            a.back = temp
            a.next.back = a
        else:
            temp.next = a
            a.back = temp

    def delete_first(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next is None:
            del(self.head)
            self.head = None
            return None
        
        temp = self.head
        self.head = self.head.next
        self.head.back = None
        del(temp)

    def delete_last(self):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.next != None:
            temp = temp.next
            
        temp.back.next = None
        del(temp)

    def delete_after(self, x):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next is None:
            return
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        temp.next = temp.next.next
        a = temp.next.back
        temp.next.back = temp
        del(a)

    def delete(self, x):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.data == x:
            a = self.head
            self.head = a.next
            self.head.back = None
            del(a)
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        if temp.next is None:
            temp.back.next = None
            del(temp)
        else:
            temp.back.next = temp.next
            temp.next.back = temp.back
            del(temp)
            
    def show(self):
        if self.head is None:
            print("empty")
            return None
        elif self.head.next == self.head:
            print(self.head.data)
            return
        else:
            temp = self.head
            while temp.next != self.head:
                print(temp.data)
                temp = temp.next