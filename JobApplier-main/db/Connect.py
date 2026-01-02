from pymongo import MongoClient
from config import *

# Global metadata table
metadata = None

def connect():
    global metadata
    try:
        if metadata is None:
            client = MongoClient(config.MONGO_URI)
            print("Mongo Database connected ✔️ ")
            db = client['Applier']
            metadata = db['SiteMetadata']
        return metadata
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        raise


def getWebsiteMetaData(name: str):
    try:
        # Use the global metadata table
        if metadata is None:
            connect()
        # Find document by name
        result = metadata.find_one({"name": name})
        if result:
            return result
        else:
            print(f"No Metadata found for website: {name}")
            return None
    except Exception as e:
        print(f"Error retrieving website data: {e}")
        raise

