# attempt = 0
# while attempt < 3:
#     attempt += 1
#     print(f"Attempt {attempt}")


posts = [{"title": "Hello", "views": 2}, 
         {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts 
           if p["views"] >= 10]
print(popular)