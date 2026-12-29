class employee:

    def __init__(self):
        print("employee created")

    def __del__(self):
        print("Destrector called")

def create_job():
    print("Creating object")
    obj = employee()
    print("End object")
    return obj





    

print("calling create_obj function.......")    
obj = create_job()
print("End project")