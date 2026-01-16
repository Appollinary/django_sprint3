from django.contrib.auth.models import User
from blog.models import Post, Category, Location
from django.utils import timezone


def test_create_post(db):
    user = User.objects.create(username="testuser")
    category = Category.objects.create(
        title="Test Category", slug="test-category"
    )
    location = Location.objects.create(name="Test Location")

    post = Post.objects.create(
        title="Test Post",
        text="Some text",
        pub_date=timezone.now(),
        author=user,
        category=category,
        location=location,
    )

    assert post.title == "Test Post"
