#list mutable / changable
a = [1,2, 3, 'Riad', 'Rifat', 2, 5]

print(a)

a[0]= 10

print(a[0])

s= 'Hello'
print(list(s))


a.append([1,2,3])

print(a)


a.reverse()
print(a)

#tuuple() -- no changable

t= (1,2,3)

# t[0]= 10

# print(t[0])

print(t)


t_r= tuple(reversed(t))
print(t_r)