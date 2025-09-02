Kết quả chạy BT :

1) URL dispatcher
URL: [/articles/2003/](http://127.0.0.1:8000/viewLayer/articles/2003/) → hiển thị "This is a special case for 2003!"
tương tự 
- URL: /articles/2024/ → hiển thị "Articles from year 2024"
- URL: /articles/2024/09/django-tutorial/ → hiển thị chi tiết bài viết

2)  http://127.0.0.1:8000/viewLayer/time/  -> It is now 2025-09-02 21:18:41.209692.
http://127.0.0.1:8000/viewLayer/check/ → trả về Page was found

http://127.0.0.1:8000/viewLayer/poll/1/ → trả về Poll A

http://127.0.0.1:8000/viewLayer/poll/99/ → trả về lỗi Http404


3) render
http://127.0.0.1:8000/viewLayer/hello/ ->  Hello, Django Student!

http://127.0.0.1:8000/viewLayer/old/ → sẽ redirect sang /hello/.

4) Async 
http://127.0.0.1:8000/viewLayer/async/?utm_source=chatgpt.com - > This is the async page inside viewLayer app!