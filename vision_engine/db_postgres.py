import os
import psycopg2
import pickle

# =================================================
# 🔌 Database Connection (Docker + Local Safe)
# =================================================

def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("POSTGRES_DB", "openshare_vision"),
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "2006"),
        host=os.getenv("POSTGRES_HOST", "localhost"),  # use "db" inside Docker
        port=os.getenv("POSTGRES_PORT", "5432"),
    )


# =================================================
# 👥 GROUP OPERATIONS
# =================================================

def get_or_create_group(uid):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT group_id FROM face_groups WHERE uid = %s LIMIT 1",
                (uid,)
            )
            row = cur.fetchone()

            if row:
                return row[0]

            cur.execute(
                "INSERT INTO face_groups (uid) VALUES (%s) RETURNING group_id",
                (uid,)
            )
            group_id = cur.fetchone()[0]
            return group_id


# =================================================
# 🧠 INSERT FACE WITH EMBEDDING
# =================================================

def insert_face(uid, image_path, group_id, distance, embedding):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO faces (
                    uid,
                    image_path,
                    group_id,
                    distance,
                    embedding
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    uid,
                    image_path,
                    group_id,
                    distance,
                    pickle.dumps(embedding)  # store safely as BYTEA
                )
            )


# =================================================
# 🔍 FETCH EMBEDDINGS FOR UID
# =================================================

def get_group_embeddings(uid):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT group_id, embedding
                FROM faces
                WHERE uid = %s
                  AND embedding IS NOT NULL
                """,
                (uid,)
            )

            return [
                (group_id, pickle.loads(embedding))
                for group_id, embedding in cur.fetchall()
            ]


# =================================================
# 🗑 DELETE OPERATIONS
# =================================================

# 🔹 Delete ONE face
def delete_face(face_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT image_path FROM faces WHERE face_id = %s",
                (face_id,)
            )
            row = cur.fetchone()

            if not row:
                return None

            image_path = row[0]

            cur.execute(
                "DELETE FROM faces WHERE face_id = %s",
                (face_id,)
            )

            return image_path  # caller deletes file


# 🔹 Delete ONE group
def delete_group(group_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT image_path FROM faces WHERE group_id = %s",
                (group_id,)
            )
            rows = cur.fetchall()

            cur.execute(
                "DELETE FROM faces WHERE group_id = %s",
                (group_id,)
            )

            cur.execute(
                "DELETE FROM face_groups WHERE group_id = %s",
                (group_id,)
            )

            return [r[0] for r in rows]


# 🔹 Delete ALL data of one UID
def delete_uid(uid):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT image_path FROM faces WHERE uid = %s",
                (uid,)
            )
            rows = cur.fetchall()

            cur.execute("DELETE FROM faces WHERE uid = %s", (uid,))
            cur.execute("DELETE FROM face_groups WHERE uid = %s", (uid,))
            cur.execute("DELETE FROM persons WHERE uid = %s", (uid,))

            return [r[0] for r in rows]
