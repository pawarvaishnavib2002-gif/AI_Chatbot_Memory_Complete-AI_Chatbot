from backend.database import get_connection

def save_memory(user_id: str, key: str, value: str):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO memories (user_id, memory_key, memory_value)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id, memory_key)
            DO UPDATE SET memory_value = excluded.memory_value
        """, (user_id, key, value))

def get_memories(user_id: str) -> dict[str, str]:
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT memory_key, memory_value
            FROM memories WHERE user_id = ?
            ORDER BY memory_key
        """, (user_id,)).fetchall()
    return {row["memory_key"]: row["memory_value"] for row in rows}

def delete_memory(user_id: str, key: str) -> bool:
    with get_connection() as conn:
        cur = conn.execute(
            "DELETE FROM memories WHERE user_id = ? AND memory_key = ?",
            (user_id, key)
        )
    return cur.rowcount > 0

def save_message(user_id: str, session_id: str, role: str, content: str):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO messages (user_id, session_id, role, content)
            VALUES (?, ?, ?, ?)
        """, (user_id, session_id, role, content))

def get_chat_history(user_id: str, session_id: str, limit: int = 10):
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT role, content, created_at
            FROM messages
            WHERE user_id = ? AND session_id = ?
            ORDER BY message_id DESC LIMIT ?
        """, (user_id, session_id, limit)).fetchall()
    return list(reversed(rows))

def get_user_sessions(user_id: str):
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT session_id, MAX(created_at) AS last_message_at,
                   COUNT(*) AS message_count
            FROM messages WHERE user_id = ?
            GROUP BY session_id ORDER BY last_message_at DESC
        """, (user_id,)).fetchall()
    return [dict(row) for row in rows]

def delete_chat_session(user_id: str, session_id: str) -> bool:
    with get_connection() as conn:
        cur = conn.execute(
            "DELETE FROM messages WHERE user_id = ? AND session_id = ?",
            (user_id, session_id)
        )
        conn.execute(
            "DELETE FROM conversation_summaries WHERE user_id = ? AND session_id = ?",
            (user_id, session_id)
        )
    return cur.rowcount > 0

def save_conversation_summary(user_id: str, session_id: str, summary: str):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO conversation_summaries (user_id, session_id, summary)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id, session_id)
            DO UPDATE SET summary = excluded.summary,
                          updated_at = CURRENT_TIMESTAMP
        """, (user_id, session_id, summary))

def get_conversation_summary(user_id: str, session_id: str):
    with get_connection() as conn:
        row = conn.execute("""
            SELECT summary FROM conversation_summaries
            WHERE user_id = ? AND session_id = ?
        """, (user_id, session_id)).fetchone()
    return row["summary"] if row else None

def delete_conversation_summary(user_id: str, session_id: str) -> bool:
    with get_connection() as conn:
        cur = conn.execute("""
            DELETE FROM conversation_summaries
            WHERE user_id = ? AND session_id = ?
        """, (user_id, session_id))
    return cur.rowcount > 0
