# CLASS WORK: Build a book dictionary that contains the title, author, year of publication, and price. Update the price. Add 'in_stock': True. Then, print out the information in a readable format.
book = {
    'title': 'The Great Gatsby',
    'author': 'F. Scott Fitzgerald',
    'year': 1925,
    'price': 10.99
}
book['price'] = 12.99
book['in_stock'] = True
if book['in_stock']:
    print('Book is in stock')
else:
    print('Book is not in stock')
print(f"Book Title: {book['title']}")
print(f"Author: {book['author']}")
print(f"Year of Publication: {book['year']}")
print(f"Price: ${book['price']}")
print(f"In Stock: {book['in_stock']}")