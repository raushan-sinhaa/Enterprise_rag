import chromadb

# ==========================
# ChromaDB Setup
# ==========================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="documents"
)

# ==========================
# Save Chunks
# ==========================

def save_chunks(
        chunks,
        embeddings,
        filename,
        username
):

    try:

        existing = collection.get(
            where={
                "$and": [
                    {"source": filename},
                    {"owner": username}
                ]
            }
        )

        if len(existing["ids"]) > 0:

            print(
                f"{filename} already exists"
            )

            return False

        current_count = collection.count()

        ids = []

        for i in range(len(chunks)):

            ids.append(
                str(current_count + i)
            )

        metadatas = []

        for i in range(len(chunks)):

            metadatas.append({
                "source": filename,
                "owner": username,
                "chunk_id": i
            })

        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return True

    except Exception as e:

        print(
            "SAVE ERROR:",
            str(e)
        )

        return False


# ==========================
# Get One Document
# ==========================

def get_document_chunks(
        filename,
        username
):

    try:

        results = collection.get(
            where={
                "$and": [
                    {"source": filename},
                    {"owner": username}
                ]
            }
        )

        return results.get(
            "documents",
            []
        )

    except Exception as e:

        print(
            "GET DOCUMENT ERROR:",
            str(e)
        )

        return []


# ==========================
# Get User Documents
# ==========================

def get_user_documents(
        username
):

    try:

        results = collection.get(
            where={
                "owner": username
            },
            include=["metadatas"]
        )

        files = set()

        for meta in results["metadatas"]:

            if meta:

                files.add(
                    meta["source"]
                )

        return list(files)

    except Exception as e:

        print(
            "USER DOCS ERROR:",
            str(e)
        )

        return []


# ==========================
# Delete Document
# ==========================

def delete_document(
        filename,
        username
):

    try:

        results = collection.get(
            where={
                "$and": [
                    {"source": filename},
                    {"owner": username}
                ]
            }
        )

        ids = results.get(
            "ids",
            []
        )

        if ids:

            collection.delete(
                ids=ids
            )

        return True

    except Exception as e:

        print(
            "DELETE ERROR:",
            str(e)
        )

        return False


# ==========================
# Check Document Exists
# ==========================

def document_exists(
        filename,
        username
):

    try:

        results = collection.get(
            where={
                "$and": [
                    {"source": filename},
                    {"owner": username}
                ]
            }
        )

        return len(
            results["ids"]
        ) > 0

    except:

        return False


# ==========================
# User Statistics
# ==========================

def get_user_stats(
        username
):

    try:

        docs = get_user_documents(
            username
        )

        return {
            "documents": len(docs)
        }

    except Exception as e:

        return {
            "error": str(e)
        }


# ==========================
# Global Statistics
# ==========================

def get_stats():

    try:

        return {
            "total_chunks":
                collection.count()
        }

    except Exception as e:

        return {
            "error": str(e)
        }


# ==========================
# Debug
# ==========================

def show_all_data():

    try:

        data = collection.get()

        print(data)

        return data

    except Exception as e:

        print(
            "DEBUG ERROR:",
            str(e)
        )

        return {}





