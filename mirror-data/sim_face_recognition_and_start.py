import sqlite3
import math
import subprocess
from pathlib import Path

DB_PATH = Path.home() / "mirror-data" / "mirror.db"
ACTIVE_USER_PATH = Path.home() / "mirror-data" / "active_user.txt"
START_UNIVERSAL = Path.home() / "MagicMirror" / "start-universal.sh"

def parse_embedding(s: str) -> list[float]:
    parts = [p.strip() for p in s.split(",") if p.strip() != ""]
    return [float(p) for p in parts]

def euclidean(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError(f"Embeddingy majú inú dĺžku: {len(a)} vs {len(b)}")
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

def main():
    # 1) Načítaj templaty z DB
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    rows = cur.execute("""
        SELECT users.name, face_templates.embedding
        FROM users
        JOIN face_templates ON users.id = face_templates.user_id
    """).fetchall()

    templates: list[tuple[str, list[float]]] = [(name, parse_embedding(emb)) for name, emb in rows]

    print("\nSIMULÁCIA FACE RECOGNITION (bez kamery)")
    print("Zadaj vektor čísel napr.: 0.10,0.20,0.30,0.40,0.50\n")

    user_input = input("Vstupné face data: ").strip()
    input_emb = parse_embedding(user_input)

    # 2) Najbližší match
    best_name = None
    best_dist = None

    for name, templ in templates:
        d = euclidean(input_emb, templ)
        if best_dist is None or d < best_dist:
            best_dist = d
            best_name = name

    # 3) (Voliteľné) threshold na "neznámy"
    # Ak chceš vždy vybrať niekoho (len tomas/gabika), nechaj threshold veľmi vysoký.
    THRESHOLD = 9999.0  # teraz vždy vyberie najbližšieho

    print("\n--- Výsledok ---")
    print(f"Najbližší match: {best_name} (vzdialenosť={best_dist:.4f})")

    if best_dist is None or best_dist > THRESHOLD:
        print("❌ Neznámy používateľ (mimo threshold)")
        return

    # 4) Zapíš meno do active_user.txt (premenná pre MagicMirror)
    ACTIVE_USER_PATH.write_text(best_name, encoding="utf-8")
    print(f"✅ Rozpoznaný používateľ: {best_name}")
    print(f"✅ Zapísané do: {ACTIVE_USER_PATH}")

    # 5) Spusti profil cez start-universal.sh
    if not START_UNIVERSAL.exists():
        print(f"❌ Nenašiel som: {START_UNIVERSAL}")
        print("Skontroluj, či existuje MagicMirror/start-universal.sh")
        return

    print(f"▶ Spúšťam profil: {START_UNIVERSAL}")
    subprocess.run([str(START_UNIVERSAL)], check=False)

if __name__ == "__main__":
    main()
