#name="Pooji"
#def display():
 #   name="Sinchu"
  #  print(name)
#display()
#print(name)


#name ="Rakesh"
#name ="Sinchu"
#def display():
 #   name  ="Pooji"
  #  name ="Manu"
  #  print(name )
#display()
#print(name )


#############################lambda function########################

#def square(x):
 #   return x*x
#print(square(5))

#square=lambda x:x*x
#print(square(2))

#cube=lambda x:x*x*x
#print(cube(3))

#add=lambda x,y:x+y
#print(add(2,3))

#sub=lambda x,y:x-y
#print(sub(5,3))

#div=lambda x,y:x/y
#print(div(10,2))

#large =lambda x,y:x if x>y else y
#print(large(10,20))

#def countdown(n):
#    if n==0:
#        return
#    print(n)
#    countdown(n-1)
#countdown(5)

#def factorial(n):
#    if n==1:
#        return 1
#    return n*factorial(n-1)
#print(factorial(6))

#def power (a,b):
#    if b==0:
#        return 1
#    return a* power(a,b-1)
#print(power(2,4))

#def prime(a, b):
#    for i in range(a, b + 1):
#       if i > 1:
#            for j in range(2, i):
#                if i % j == 0:
#                    break
#            else:
#                print(i)
#prime(1, 20)

#def fibonacci(n):
#    if n <= 0:
#        return []
#    elif n == 1:
#        return [0]
#    elif n == 2:
#      return [0,1]
#    else:
#        fib_series = [0, 1]
 #       for i in range(2, n):
 #           next_number = fib_series[i - 1] + fib_series[i - 1]
 #            fib_series.append(next_number)
  #          return fib_series