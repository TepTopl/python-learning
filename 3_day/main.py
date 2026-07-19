# # distance_to_origin()
# # √(x² + y²)


# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __str__(self):
#         return f'Point(x={self.x}, y={self.y})'
    

#     def __repr__(self):
#         return f'Point({self.x}, {self.y})'
    
#     def distance_to_origin(self):
#         return (self.x**2 + self.y**2)**0.5

#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y
    
#     def __hash__(self):
#         return hash((self.x, self.y))


# dist = Point(3, 5)
# dist1 = Point(3, 5)
# dist2 = Point(3, 6)

# # print(str(dist))

# # print(repr(dist))
# # print(dist == dist1)
# # print(dist == dist2)


# dct = {}

# dct[dist] = 1
# print(dct)



class User:

    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

    def __str__(self):
        return f"User: {self.username} ({self.email})"

    def __repr__(self):
        return f"User(id={self.id}, username='{self.username}', email='{self.email}')"
    
    def __eq__(self, other):
        return self.id == other.id
    
    def __hash__(self): 
        return hash((self.id))
    
    def __lt__(self, other):
            return self.id < other.id



user1 = User(1, "alice", "alice@example.com")
user2 = User(2, "bob", "bob@example.com")
user3 = User(1, "alice_new", "alice_new@example.com")


print(user1)           # "User: alice (alice@example.com)"
print(repr(user1))     # "User(id=1, username='alice', email='alice@example.com')"

print(user1 == user3)  # True (одинаковый id)
print(user1 == user2)  # False

# # В множестве
users = {user1, user2, user3}
print(len(users))  # 2 (user1 и user3 — одинаковые)

# Сортировка
users_list = [user2, user1, user3]
users_list.sort()
print([u.id for u in users_list])  # [1, 1, 2]