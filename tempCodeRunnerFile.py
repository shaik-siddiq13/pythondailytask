def return_dictionary(func):
    def wrapper():
        result = func()
        if isinstance(result,dict):
            return result
        return {"result":result}
    return wrapper
@return_dictionary
def data():
    return "Python"

print(data())