# DailyBuzz – Blog & News Website

DailyBuzz is a simple blog and news website developed using Python and Django. It allows users to create accounts, log in, and share blog posts and news articles with others. Users can create, view, edit, and delete their own posts, including uploading images. Each post can be organized into different categories, such as Celebrity, Travel, Sports, and other topics.

The website includes a homepage, an all post , individual post details. It also uses Django's admin panel to manage posts, categories, comments, and users.

## Features

- Register and log in
- Create and edit posts
- Delete posts
- Upload images with posts
- Organize posts into categories
- Manage posts, categories, comments, and users from the Django admin panel

## Technologies Used

- Python
- Django 6.1.4
- Pillow 13.0.0 (image uploads)
- SQLite (Django's default database)
- HTML
-CSS (internal styles)

## Project Structure

Apps ---- Purpose
accounts= User registration and login 
blog= Posts, categories, and comments 

## Database Design

The blog app has three models. User accounts use Django's built-in User model.


Category= name, description =Groups posts by topic .
Post=title, content, image, author (→ User), category (→ Category), created_at = Stores a blog or news article 
Comment=post (→ Post), author (→ User), message =Stores a comment on a post (added through the admin panel) 

Relationships:

- One user can write many posts and many comments.
- One category can contain many posts.
- One post can have many comments.

## How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Start the server with the commands above, then open `http://127.0.0.1:8000/` in your browser. This link only works while the server is running on your own computer.
