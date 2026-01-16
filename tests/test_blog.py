import pytest
from django.urls import reverse
from django.utils import timezone
from blog.models import Post, Category, Location
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_create_post_category_location():
    # Пользователь
    user = User.objects.create_user(username="user1", password="pass")

    # Категория
    cat = Category.objects.create(title="Cat1", slug="cat1", is_published=True)

    # Локация
    loc = Location.objects.create(name="Earth")

    # Пост
    post = Post.objects.create(
        title="Test Post",
        text="Some content",
        pub_date=timezone.now(),
        author=user,
        category=cat,
        location=loc,
        is_published=True
    )

    assert post.pk is not None
    assert post.category == cat
    assert post.location == loc
    assert post.author == user

@pytest.mark.django_db
def test_index_view(client):
    user = User.objects.create_user(username="user2", password="pass")
    cat = Category.objects.create(title="Cat2", slug="cat2", is_published=True)
    Post.objects.create(title="Post 2", text="Text 2", pub_date=timezone.now(),
                        author=user, category=cat, is_published=True)

    url = reverse("blog:index")
    response = client.get(url)

    assert response.status_code == 200
    assert "Post 2" in response.content.decode()
