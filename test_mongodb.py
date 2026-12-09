from pymongo import MongoClient
uri = "mongodb+srv://shinhaovijit_db_user:<PASSWORD>@cluster0.nrs4nrr.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)