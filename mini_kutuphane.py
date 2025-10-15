from datetime import datetime, timedelta
import json
from typing import List, Dict, Optional

def _today_str() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def _in_days_str(days: int) -> str:
    return (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")

BOOKS: List[Dict] = [
    {"id": 1, "title": "Dune", "author": "Frank Herbert", "available": True,  "borrower": None, "due_date": None},
    {"id": 2, "title": "Kurk Mantolu Madonna", "author": "Sabahattin Ali", "available": True,  "borrower": None, "due_date": None},
    {"id": 3, "title": "1984", "author": "George Orwell", "available": False, "borrower": "ayse", "due_date": _in_days_str(-2)},  # gecikmiş örnek
]

#Görev 1
def _next_book_id(books: List[Dict]) -> int:
    """Boş listeyse 1, doluysa en büyük id + 1 döndürür."""
    if not books:
        return 1
    return max((b.get("id", 0) for b in books), default=0) + 1


#Görev 2
def add_book(books: List[Dict], title: str, author: str) -> Dict:
    title = title.strip()
    author = author.strip()

    if not title or not author:
        raise ValueError("Title and author cannot be empty.")

    new_book = {
        "id": _next_book_id(books),
        "title": title,
        "author": author,
        "available": True,
        "borrower": None,
        "due_date": None,
    }
    books.append(new_book)
    return new_book

#Görev 3
def search_books(books: List[Dict], query: str) -> List[Dict]:
    if not query or not query.strip():
        return []

    q = query.strip().lower()
    results = []
    for b in books:
        title = (b.get("title") or "").lower()
        author = (b.get("author") or "").lower()
        if q in title or q in author:
            results.append(b)
    return results

#Görev 4 
def borrow_book(books: List[Dict], book_id: int, username: str, days: int = 14) -> bool:
    for b in books:
        if b.get("id") == book_id:
            if b.get("available", False):
                b["available"] = False
                b["borrower"] = username
                b["due_date"] = _in_days_str(days)
                return True
            else:
                return False
    return False


#Görev 5
def return_book(books: List[Dict], book_id: int) -> bool:
    for b in books:
        if b.get("id") == book_id:
            b["available"] = True
            b["borrower"] = None
            b["due_date"] = None
            return True
    return False



#Görev 6 
def list_overdue(books: List[Dict], today: Optional[str] = None) -> List[Dict]:
    """Bugüne göre teslim tarihi geçmiş kitapları döndürür."""
    if today is None:
        today = _today_str()

    overdue = []
    for b in books:
        due = b.get("due_date")
        if not b.get("available", True) and due is not None and due < today:
            overdue.append(b)
    return overdue  


#Görev 7
def save_to_file(books: List[Dict], path: str) -> None:
    """books listesini JSON olarak kaydeder."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def load_from_file(path: str) -> List[Dict]:
    """Dosyayı okuyup kitap listesi döndürür; yoksa boş liste."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

#keyfi 
def _demo():
    print("Demo: kitap ara 'an'")
    print(search_books(BOOKS, "an"))

if __name__ == "__main__":
    _demo()






