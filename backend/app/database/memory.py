from app.database.database import database


class Memory:

    def save_message(
        self,
        thread_id: str,
        role: str,
        content: str,
    ):

        cursor = database.conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages(
                thread_id,
                role,
                content
            )

            VALUES(?,?,?)
            """,
            (
                thread_id,
                role,
                content,
            ),
        )

        database.conn.commit()

    def load_history(
        self,
        thread_id: str,
        limit: int = 10,
    ):

        cursor = database.conn.cursor()

        cursor.execute(
            """
            SELECT role,content

            FROM messages

            WHERE thread_id=?

            ORDER BY id DESC

            LIMIT ?
            """,
            (
                thread_id,
                limit,
            ),
        )

        rows = cursor.fetchall()

        history = []

        for row in reversed(rows):

            history.append(
                {
                    "role": row["role"],
                    "content": row["content"],
                }
            )

        return history

    def clear(
        self,
        thread_id: str,
    ):

        cursor = database.conn.cursor()

        cursor.execute(
            """
            DELETE FROM messages

            WHERE thread_id=?
            """,
            (thread_id,),
        )

        database.conn.commit()


memory = Memory()