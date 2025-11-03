import requests 
from bs4 import BeautifulSoup 
def fetch_quora(query="osint", limit=5): 
 url = f"https://www.quora.com/search?q={query}"  
 headers = {
     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
 }
 response = requests.get(url, headers=headers)
 soup = BeautifulSoup(response.text, "html.parser")
 results = [] 
 # Since Quora requires JS, this will likely return empty, but we try
 selectors = [
     ("span", {"class": "q-text"}),
     ("div", {"class": "q-box"}),
     ("a", {"class": "question_link"}),
     ("span", {"class": "ui_qtext_rendered_qtext"})
 ]
 for selector in selectors:
     elements = soup.find_all(*selector)
     if elements:
         for i, q in enumerate(elements[:limit]):
             text = q.get_text().strip()
             if text:
                 results.append({ 
                     "platform": "quora", 
                     "user": "anonymous", 
                     "timestamp": "N/A", 
                     "text": text, 
                     "url": url 
                 })
         break
 return results 
