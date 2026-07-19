# user_ids = [101, 102, 103, 101, 102, 101, 104, 102, 101]

# entrance = {} 

# for user in user_ids:
#     # id = user % 100
#     if user in entrance:
#         entrance[user] += 1
#     else:
#         entrance[user] = 1
    
# print(max(entrance, key=entrance.get))



# post_a_likes = [1, 2, 3, 4, 5]
# post_b_likes = [4, 5, 6, 7, 8]

# a = set(post_a_likes)
# b = set(post_b_likes)

# dif = a - b
# i = a&b
# print(dif)
# print(i)



# words = ["eat", "tea", "tan", "ate", "nat", "bat"]

# anagrams = {}

# for word in words:
#     key = ''.join(sorted(word))  # сортируем буквы
    
#     if key in anagrams:
#        anagrams[key].append(word)
#     else:
#         anagrams[key] = [word]   

# print(list(anagrams.values()))


nums = [2, 7, 11, 15]
target = 9

def summer(num: list, target: int) -> list:
    seen = {}  # словарь: {число: его_индекс}

    for index, num in enumerate(nums):
        complement = target - num  # какое число нужно найти
        
        if complement in seen:  # уже видели такое?
            return [seen[complement], index]  # верни индексы
        
        seen[num] = index  # запомни текущее число и его индекс

print(summer(nums, target))