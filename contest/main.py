def array_diff(lst1: list, lst2: list) -> list:
    result = []
    for part in lst1:
        if part not in lst2:
            result.append(part)
    return result

def sum_pairs(nums: list, summ: int) -> list:
    was = []
    for current in nums:
        result = summ - current
        if result in was:
            return [result, current]
        if current not in was:
            was.append(current)
    return None


def remove_duplicate_ids(obj: dict) -> dict:
    sorted_keys = sorted(obj.keys(), key=int, reverse=True)
    
    was = set()
    result = {}
    
    for key in sorted_keys:
        un = []
        for letter in obj[key]:
            if letter not in was and letter not in un:
                un.append(letter)
        
        for letter in un:
            was.add(letter)
        result[key] = un
    
    return result

def lazy(n):
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            count += 1
            
            if n == 1:
                return func(*args, **kwargs)
            if n == -1:
                return None
                
            if n > 0:
                if count % n == 1:
                    return func(*args, **kwargs)
                return None
            else:
                if count % (-n) == 0:
                    return None
                return func(*args, **kwargs)
        return wrapper
    return decorator
